#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CS305 Lab Assignment 2: RIPv2 and RIPng on the Alpine router A1.

Use -n/-p for IPv4, -n6/-p6 for IPv6, and -i to name the two interfaces.
-t 0 runs continuously. -t N (or -s N) prints the routing table after N seconds.
The default split horizon policy is omission. --poison-reverse selects metric 16.
"""


import argparse
import copy
import os
import queue
import signal
import socket
import struct
import subprocess
import sys
import threading
import time

# --------------------------------------------------------------------------- #
# Constants
# --------------------------------------------------------------------------- #
RIP_VERSION = 2
RIP_PORT = 520
RIP_MCAST = "224.0.0.9"
RIP_INF = 16

RIPNG_VERSION = 1
RIPNG_PORT = 521
RIPNG_MCAST = "ff02::9"

DEFAULT_UPDATE_INTERVAL = 30
DEFAULT_ROUTE_TIMEOUT = 180
DEFAULT_ROUTE_FLUSH = 240
TABLE_REPORT_INTERVAL = 120

AFI_IP = 2
AFI_IP6 = 0x0666          # Internal address-family identifier
RIP_ROUTE_PROTOCOL = 189
RIP_HEADER = struct.Struct("!BBH")
RIPV2_ENTRY = struct.Struct("!HHIIII")
RIPNG_ENTRY = struct.Struct("!16sHBB")
RIPNG_NEXT_HOP = 0xFF
RIPV2_MAX_ENTRIES = 25
IP_PKTINFO = getattr(socket, "IP_PKTINFO", 8)
IPV6_PKTINFO = getattr(socket, "IPV6_PKTINFO", 50)
IPV6_RECVPKTINFO = getattr(socket, "IPV6_RECVPKTINFO", 49)
V4_PKTINFO = struct.Struct("=I4s4s")
V6_PKTINFO = struct.Struct("=16sI")

STOP = threading.Event()
OUTPUT = None


class LogOutput:
    """Write diagnostics independently of the routing workers."""

    def __init__(self, fd):
        self.fd = fd
        self.messages = queue.Queue(maxsize=128)
        self.writer = threading.Thread(target=self._write, daemon=True)
        self.writer.start()

    def _write(self):
        for message in iter(self.messages.get, None):
            data = memoryview((message + "\n").encode("utf-8", errors="replace"))
            try:
                while data:
                    data = data[os.write(self.fd, data):]
            except OSError:
                return

    def append(self, message):
        try:
            self.messages.put_nowait(message)
        except queue.Full:
            pass

    def close(self):
        try:
            self.messages.put(None, timeout=0.25)
        except queue.Full:
            return
        self.writer.join(timeout=1)


def log(msg: str) -> None:
    if OUTPUT is None:
        print(msg, flush=True)
    else:
        OUTPUT.append(msg)


# --------------------------------------------------------------------------- #
# IPv4 helpers
# --------------------------------------------------------------------------- #
def v4_to_int(addr: str) -> int:
    parts = [int(x) for x in addr.split(".")]
    if len(parts) != 4 or any(p < 0 or p > 255 for p in parts):
        raise ValueError("bad IPv4 address: %r" % addr)
    return (parts[0] << 24) | (parts[1] << 16) | (parts[2] << 8) | parts[3]


def int_to_v4(value: int) -> str:
    return "%d.%d.%d.%d" % ((value >> 24) & 0xFF, (value >> 16) & 0xFF, (value >> 8) & 0xFF, value & 0xFF)


def v4_mask(prefix: int) -> int:
    return (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF


def v4_prefix_to_mask(prefix: int) -> str:
    return int_to_v4(v4_mask(prefix))


def v4_mask_to_prefix(mask: str) -> int:
    value = v4_to_int(mask)
    prefix = bin(value).count("1")
    if value != v4_mask(prefix):
        raise ValueError("noncontiguous IPv4 mask: %s" % mask)
    return prefix


def v4_network(addr: str, prefix: int):
    net = v4_to_int(addr) & v4_mask(prefix)
    return int_to_v4(net), prefix


# --------------------------------------------------------------------------- #
# IPv6 helpers (socket.inet_pton/ntop; no extra network library)
# --------------------------------------------------------------------------- #
def v6_pack(addr: str) -> bytes:
    return socket.inet_pton(socket.AF_INET6, addr)


def v6_unpack(raw: bytes) -> str:
    return socket.inet_ntop(socket.AF_INET6, raw)


def v6_network(addr: str, prefix: int):
    raw = bytearray(v6_pack(addr))
    full, rem = divmod(prefix, 8)
    for i in range(full, 16):
        raw[i] = 0 if i > full else raw[i] & (0xFF << (8 - rem) & 0xFF)
    return v6_unpack(bytes(raw)), prefix


def v6_is_link_local(raw):
    return raw[0] == 0xFE and raw[1] & 0xC0 == 0x80


# --------------------------------------------------------------------------- #
# Kernel route helpers
# --------------------------------------------------------------------------- #
def _run_ip(args, *, capture=False):
    try:
        return subprocess.run(args, stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL, timeout=5, check=True)
    except (OSError, subprocess.SubprocessError):
        return None


def kernel_route_add(afi: int, dst: str, prefix: int, nexthop: str, dev: str) -> bool:
    ip = ["ip"] if afi == AFI_IP else ["ip", "-6"]
    result = _run_ip(ip + ["route", "replace", "%s/%d" % (dst, prefix),
                           "via", nexthop, "dev", dev, "proto", str(RIP_ROUTE_PROTOCOL)])
    return result is not None


def kernel_route_del(afi: int, dst: str, prefix: int) -> bool:
    ip = ["ip"] if afi == AFI_IP else ["ip", "-6"]
    selector = ["%s/%d" % (dst, prefix), "proto", str(RIP_ROUTE_PROTOCOL)]
    if _run_ip(ip + ["route", "del"] + selector) is not None:
        return True

    # Linux may have removed the route itself when its interface went down.
    existing = _run_ip(ip + ["route", "show", "exact"] + selector, capture=True)
    return existing is not None and not existing.stdout.strip()


# --------------------------------------------------------------------------- #
# Routing table
# --------------------------------------------------------------------------- #
class Route:
    __slots__ = ("afi", "dst", "prefix", "nexthop", "metric", "iface",
                 "origin", "last_update", "last_kernel_sync", "gc_deadline", "refreshes")

    def __init__(self, afi, dst, prefix, nexthop, metric, iface, *, origin=None, now=None):
        if now is None:
            now = time.time()
        self.afi = afi
        self.dst = dst
        self.prefix = prefix
        self.nexthop = nexthop
        self.metric = metric
        self.iface = iface
        self.origin = origin or nexthop
        self.last_update = now
        self.last_kernel_sync = now
        self.gc_deadline = None
        self.refreshes = 0

    @property
    def key(self):
        return (self.afi, self.dst, self.prefix)

    def __str__(self):
        state = " (gc until %.0f)" % self.gc_deadline if self.gc_deadline is not None else ""
        return "%-40s via %-16s dev %-6s metric %2d%s" % (
            "%s/%d" % (self.dst, self.prefix), self.nexthop, self.iface, self.metric, state)


class RouteTable:
    def __init__(self, timeout: int, flush: int, *, clock=None):
        self.timeout = timeout
        self.flush = flush
        # Route timestamps retain the Unix-time convention of the framework.
        self.clock = clock if clock is not None else lambda: time.time()
        self.lock = threading.Lock()
        self.routes = {}
        self.direct = set()
        self.pending_withdrawals = set()
        self.retry_withdrawal_at = 0.0
        self.deadlines_changed = threading.Event()

    def add_direct(self, afi, dst, prefix):
        with self.lock:
            self.direct.add((afi, dst, prefix))

    def is_direct(self, afi, dst, prefix):
        return (afi, dst, prefix) in self.direct

    def _poison(self, route, now):
        route.metric = RIP_INF
        route.gc_deadline = now + self.flush
        key = route.key
        if not kernel_route_del(*key):
            if not self.pending_withdrawals:
                self.retry_withdrawal_at = self.clock() + 1.0
            self.pending_withdrawals.add(key)
            log("[route] kernel withdrawal failed for %s/%d; will retry" %
                (route.dst, route.prefix))

    def update(self, afi, dst, prefix, nexthop, metric, iface, *, origin=None) -> str:
        """Apply a decoded route advertisement and synchronize its kernel entry."""
        key = (afi, dst, prefix)
        origin = origin or nexthop
        with self.lock:
            if self.is_direct(*key) or not 1 <= metric <= RIP_INF:
                return "ignored"

            current = self.routes.get(key)
            from_owner = current is not None and (origin, iface) == (current.origin, current.iface)
            now = self.clock()
            if metric == RIP_INF:
                if not from_owner or current.gc_deadline is not None:
                    return "ignored"
                self._poison(current, now)
                self.deadlines_changed.set()
                return "poisoned; garbage collection in %ds" % self.flush

            if current is not None:
                same_hop = (nexthop, iface) == (current.nexthop, current.iface)
                if same_hop and current.gc_deadline is None:
                    changed = metric != current.metric
                    current.metric = metric
                    current.origin = origin
                    current.last_update = now
                    current.refreshes += 1
                    self.deadlines_changed.set()
                    # Reconcile an entry after a link flap without an ip subprocess per packet.
                    if now - current.last_kernel_sync >= 1.0:
                        current.last_kernel_sync = now
                        if not kernel_route_add(afi, dst, prefix, nexthop, iface):
                            return "refreshed timer; kernel refresh failed"
                    if changed:
                        return "refresh metric"
                    return "refresh" if current.refreshes == 1 else "unchanged"
                if metric >= current.metric:
                    return "ignored"

            if not kernel_route_add(afi, dst, prefix, nexthop, iface):
                return "kernel install failed"
            self.pending_withdrawals.discard(key)
            self.routes[key] = Route(afi, dst, prefix, nexthop, metric, iface,
                                     origin=origin, now=now)
            self.deadlines_changed.set()
            if current is None:
                return "new"
            return "replace; cancelled garbage collection" if current.gc_deadline is not None else "replace"

    def expire(self):
        """Withdraw expired routes, then remove them when garbage collection ends."""
        with self.lock:
            if self.pending_withdrawals and self.clock() >= self.retry_withdrawal_at:
                for key in tuple(self.pending_withdrawals):
                    if kernel_route_del(*key):
                        self.pending_withdrawals.remove(key)
                self.retry_withdrawal_at = self.clock() + 1.0

            now = self.clock()
            changed = False
            for key, route in list(self.routes.items()):
                if route.gc_deadline is not None:
                    if now >= route.gc_deadline:
                        del self.routes[key]
                        elapsed = now - (route.gc_deadline - self.flush)
                        log("[route] garbage-collected %s/%d after %.1fs at metric=16" %
                            (route.dst, route.prefix, elapsed))
                        changed = True
                elif now - route.last_update >= self.timeout:
                    self._poison(route, now)
                    log("[route] timed out %s/%d; metric=16, garbage collection in %ds "
                        "(%.1fs since last update)" %
                        (route.dst, route.prefix, self.flush, now - route.last_update))
                    changed = True
            return changed

    def time_until_next_deadline(self):
        with self.lock:
            deadlines = [route.last_update + self.timeout if route.gc_deadline is None
                         else route.gc_deadline for route in self.routes.values()]
            if self.pending_withdrawals:
                deadlines.append(self.retry_withdrawal_at)
            if deadlines:
                return max(0.0, min(deadlines) - self.clock())
            return None

    def snapshot(self, *, stable=False):
        with self.lock:
            routes = [self.routes[key] for key in sorted(self.routes)]
            return [copy.copy(route) for route in routes] if stable else routes

    def lookup(self, afi, *, stable=False):
        return [route for route in self.snapshot(stable=stable) if route.afi == afi]


# --------------------------------------------------------------------------- #
# Message construction / parsing
# --------------------------------------------------------------------------- #
def _parse_header(data, expected_version):
    if len(data) < RIP_HEADER.size or (len(data) - RIP_HEADER.size) % 20:
        return None
    cmd, version, reserved = RIP_HEADER.unpack_from(data)
    if cmd not in (1, 2) or version != expected_version or reserved:
        return None
    return cmd, version


def build_ripv2_response(entries):
    """Encode (destination, prefix length, next hop, metric) entries."""
    packet = bytearray(RIP_HEADER.pack(2, RIP_VERSION, 0))
    for dst, prefix, nexthop, metric in entries:
        if not 0 <= prefix <= 32 or not 1 <= metric <= RIP_INF:
            raise ValueError("invalid RIPv2 prefix length or metric")
        mask = v4_mask(prefix)
        packet += RIPV2_ENTRY.pack(AFI_IP, 0, v4_to_int(dst) & mask, mask,
                                   v4_to_int(nexthop), metric)
    return bytes(packet)


def parse_ripv2(data):
    header = _parse_header(data, RIP_VERSION)
    if header is None or len(data) > RIP_HEADER.size + RIPV2_MAX_ENTRIES * RIPV2_ENTRY.size:
        return None

    cmd, version = header
    entries = []
    payload = data[RIP_HEADER.size:]
    for afi, tag, dst, mask, nexthop, metric in RIPV2_ENTRY.iter_unpack(payload):
        if afi == 0 and cmd == 1 and len(payload) == RIPV2_ENTRY.size:
            if (tag, dst, mask, nexthop, metric) == (0, 0, 0, 0, RIP_INF):
                return cmd, version, []
        if afi != AFI_IP or not 1 <= metric <= RIP_INF:
            continue
        try:
            prefix = v4_mask_to_prefix(int_to_v4(mask))
        except ValueError:
            continue
        entries.append((int_to_v4(dst & mask), prefix, int_to_v4(nexthop), metric))
    return (cmd, version, entries) if entries or (cmd == 2 and not payload) else None


def build_ripng_response(entries):
    """Encode IPv6 route entries and optional scoped next-hop entries."""
    packet = bytearray(RIP_HEADER.pack(2, RIPNG_VERSION, 0))
    last_hop = bytes(16)
    for dst, prefix, nexthop, metric in entries:
        if not 0 <= prefix <= 128 or not 1 <= metric <= RIP_INF:
            raise ValueError("invalid RIPng prefix length or metric")
        hop = v6_pack(nexthop)
        if any(hop) and not v6_is_link_local(hop):
            raise ValueError("RIPng next hop must be link-local or ::")
        if hop != last_hop:
            packet += RIPNG_ENTRY.pack(hop, 0, 0, RIPNG_NEXT_HOP)
            last_hop = hop
        network, _ = v6_network(dst, prefix)
        packet += RIPNG_ENTRY.pack(v6_pack(network), 0, prefix, metric)
    return bytes(packet)


def parse_ripng(data):
    header = _parse_header(data, RIPNG_VERSION)
    if header is None:
        return None

    cmd, version = header
    entries = []
    nexthop = "::"
    payload = data[RIP_HEADER.size:]
    for raw, _tag, prefix, metric in RIPNG_ENTRY.iter_unpack(payload):
        if (cmd == 1 and len(payload) == RIPNG_ENTRY.size and
                not any(raw) and prefix == 0 and metric == RIP_INF):
            return cmd, version, []
        if metric == RIPNG_NEXT_HOP and cmd == 2:
            nexthop = v6_unpack(raw) if v6_is_link_local(raw) else "::"
            continue
        if not 0 <= prefix <= 128 or not 1 <= metric <= RIP_INF:
            continue
        if raw[0] == 0xFF or v6_is_link_local(raw):
            continue
        dst, _ = v6_network(v6_unpack(raw), prefix)
        entries.append((dst, prefix, nexthop, metric))
    return (cmd, version, entries) if entries or (cmd == 2 and not payload) else None


# --------------------------------------------------------------------------- #
# Interface endpoints and multicast sockets
# --------------------------------------------------------------------------- #
class Endpoint:
    def __init__(self, afi, iface, addr, prefix, ifindex):
        self.afi = afi
        self.iface = iface
        self.addr = addr
        self.prefix = prefix
        self.ifindex = ifindex
        self.net = v4_network(addr, prefix) if afi == AFI_IP else v6_network(addr, prefix)
        self.update_ready = threading.Event()

    def send(self, sock, entries, peer=None):
        if self.afi == AFI_IP:
            dst = peer or (RIP_MCAST, RIP_PORT)
            control = (socket.IPPROTO_IP, IP_PKTINFO,
                       V4_PKTINFO.pack(self.ifindex, socket.inet_aton(self.addr), bytes(4)))
            build = build_ripv2_response
        else:
            dst = (peer[0], peer[1], 0, self.ifindex) if peer else (
                RIPNG_MCAST, RIPNG_PORT, 0, self.ifindex)
            control = (socket.IPPROTO_IPV6, IPV6_PKTINFO,
                       V6_PKTINFO.pack(bytes(16), self.ifindex))
            build = build_ripng_response

        # Each batch fits RIPv2's 25-entry limit and IPv6's minimum MTU.
        for start in range(0, len(entries), RIPV2_MAX_ENTRIES):
            payload = build(entries[start:start + RIPV2_MAX_ENTRIES])
            sock.sendmsg([payload], [control], 0, dst)


def _cmsg_ifindex(ancdata, afi):
    for level, kind, data in ancdata:
        if afi == AFI_IP and (level, kind) == (socket.IPPROTO_IP, IP_PKTINFO):
            if len(data) >= V4_PKTINFO.size:
                return V4_PKTINFO.unpack_from(data)[0]
        if afi == AFI_IP6 and (level, kind) == (socket.IPPROTO_IPV6, IPV6_PKTINFO):
            if len(data) >= V6_PKTINFO.size:
                return V6_PKTINFO.unpack_from(data)[1]
    return None


def open_rx(afi, endpoints, _table, _state):
    """Use one socket per family for both directions so unicast reaches the reader."""
    family = socket.AF_INET if afi == AFI_IP else socket.AF_INET6
    sock = socket.socket(family, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        if afi == AFI_IP:
            sock.setsockopt(socket.IPPROTO_IP, IP_PKTINFO, 1)
            sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 1)
            sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_LOOP, 0)
            sock.bind(("", RIP_PORT))
            for ep in endpoints:
                membership = struct.pack("=4s4si", socket.inet_aton(RIP_MCAST),
                                         socket.inet_aton(ep.addr), ep.ifindex)
                sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, membership)
        else:
            sock.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
            sock.setsockopt(socket.IPPROTO_IPV6, IPV6_RECVPKTINFO, 1)
            sock.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_MULTICAST_HOPS, 255)
            sock.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_MULTICAST_LOOP, 0)
            sock.bind(("::", RIPNG_PORT))
            for ep in endpoints:
                membership = V6_PKTINFO.pack(v6_pack(RIPNG_MCAST), ep.ifindex)
                sock.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_JOIN_GROUP, membership)
        sock.settimeout(1.0)
    except OSError:
        sock.close()
        raise
    return sock, {ep.ifindex: ep for ep in endpoints}


def rx_loop(afi, sock, by_index, table, state):
    port = RIP_PORT if afi == AFI_IP else RIPNG_PORT
    parse = parse_ripv2 if afi == AFI_IP else parse_ripng
    neighbors_seen = set()
    while not STOP.is_set():
        try:
            data, anc, flags, src = sock.recvmsg(65535, 128)
        except socket.timeout:
            continue
        except OSError as exc:
            if not STOP.is_set():
                log("[rx] receive failed: %s" % exc)
            return

        ep = by_index.get(_cmsg_ifindex(anc, afi))
        if ep is None or flags & (socket.MSG_TRUNC | socket.MSG_CTRUNC):
            continue
        if src[0] in state.local_addrs:
            continue
        parsed = parse(data)
        if parsed is None:
            continue

        cmd, _version, entries = parsed
        if cmd == 1:
            reply = _request_entries(state, afi, ep.iface, entries, diagnostic=src[1] != port)
            try:
                ep.send(sock, reply, peer=src)
            except OSError as exc:
                log("[rx] Request reply failed: %s" % exc)
            continue

        if src[1] != port:
            continue
        if afi == AFI_IP and v4_network(src[0], ep.prefix) != ep.net:
            continue
        if afi == AFI_IP6 and not v6_is_link_local(v6_pack(src[0])):
            continue

        neighbor = (src[0], ep.iface)
        if neighbor not in neighbors_seen:
            neighbors_seen.add(neighbor)
            log("[rx] Response from %-16s via %-5s: %d entries" %
                (src[0], ep.iface, len(entries)))
        routes_changed = False
        for dst, prefix, nexthop, metric in entries:
            if nexthop in ("0.0.0.0", "::") or nexthop in state.local_addrs:
                nexthop = src[0]
            elif afi == AFI_IP and v4_network(nexthop, ep.prefix) != ep.net:
                nexthop = src[0]
            # The receiving link adds one hop before the route is advertised onward.
            metric = min(metric + 1, RIP_INF)
            action = table.update(afi, dst, prefix, nexthop, metric, ep.iface, origin=src[0])
            if action.startswith(("new", "replace", "poisoned", "refresh metric")):
                routes_changed = True
            if action.startswith("refresh"):
                action += "; timeout reset to %ds" % table.timeout
            if action not in ("ignored", "unchanged"):
                log("      %-32s metric=%-2d via %s -> %s" %
                    ("%s/%d" % (dst, prefix), metric, nexthop, action))
        if routes_changed:
            state.request_update()


def _full_table_entries(state, afi, iface, poison=False):
    """Advertise connected and learned routes with per-interface split horizon."""
    unspecified = "0.0.0.0" if afi == AFI_IP else "::"
    local_networks = {ep.net for ep in state.endpoints if ep.afi == afi and ep.iface == iface}
    connected = {ep.net for ep in state.endpoints if ep.afi == afi} - local_networks
    entries = [(dst, prefix, unspecified, 1) for dst, prefix in sorted(connected)]
    for route in state.table.lookup(afi, stable=True):
        if route.iface == iface and not poison:
            continue
        metric = RIP_INF if route.iface == iface else route.metric
        entries.append((route.dst, route.prefix, unspecified, metric))
    return entries


def _request_entries(state, afi, iface, requested, *, diagnostic):
    """Return the requested prefixes, or the normal advertisement for a whole-table query."""
    if requested and diagnostic:
        # A specific diagnostic query reports the local metric, including an
        # unreachable entry retained for garbage collection.
        metrics = {ep.net: 1 for ep in state.endpoints if ep.afi == afi}
        metrics.update({(rt.dst, rt.prefix): rt.metric for rt in state.table.lookup(afi, stable=True)})
    else:
        advertised = _full_table_entries(state, afi, iface, poison=state.poison_reverse)
        if not requested:
            return advertised
        metrics = {(dst, prefix): metric for dst, prefix, _, metric in advertised}

    unspecified = "0.0.0.0" if afi == AFI_IP else "::"
    return [(dst, prefix, unspecified, metrics.get((dst, prefix), RIP_INF))
            for dst, prefix, _, _ in requested]


# --------------------------------------------------------------------------- #
# Main flow
# --------------------------------------------------------------------------- #
class State:
    def __init__(self, update_interval, timeout, flush, *, clock=None):
        self.update_interval = update_interval
        self.table = RouteTable(timeout, flush, clock=clock)
        self.endpoints = []
        self.local_addrs = set()
        self.poison_reverse = False

    def request_update(self):
        for ep in self.endpoints:
            ep.update_ready.set()


def tx_loop(ep, sock, state):
    log("[tx] %-5s (%s) ready; sending every %gs" % (ep.iface, ep.addr, state.update_interval))
    first = True
    next_periodic = time.monotonic()
    while not STOP.is_set():
        ep.update_ready.clear()
        if STOP.is_set():
            return
        now = time.monotonic()
        if now >= next_periodic:
            next_periodic = now + state.update_interval
        entries = _full_table_entries(state, ep.afi, ep.iface, poison=state.poison_reverse)
        if entries:
            try:
                ep.send(sock, entries)
            except OSError as exc:
                log("[tx] %s send failed: %s" % (ep.iface, exc))
            else:
                if first:
                    log("[tx] %-5s first send %d entries: %s" % (
                        ep.iface, len(entries),
                        ", ".join("%s/%d m%d" % (d, p, m) for d, p, _nh, m in entries)))
                    first = False
        if ep.update_ready.wait(max(0.0, next_periodic - time.monotonic())):
            # Coalesce route changes while keeping the normal periodic schedule.
            ready_at = min(now + 1.0, next_periodic)
            STOP.wait(max(0.0, ready_at - time.monotonic()))


def aging_loop(state):
    table = state.table
    while not STOP.is_set():
        table.deadlines_changed.clear()
        if STOP.is_set():
            return
        if table.expire():
            state.request_update()
        table.deadlines_changed.wait(table.time_until_next_deadline())


def print_table(state, title="CURRENT ROUTE TABLE"):
    snap = state.table.snapshot(stable=True)
    now = state.table.clock()
    lines = ["\n==== %s (%d routes) ====" % (title, len(snap))]
    for route in snap:
        if route.gc_deadline is None:
            remaining = max(0.0, route.last_update + state.table.timeout - now)
            timer = "timeout in %.1fs, %d refreshes" % (remaining, route.refreshes)
        else:
            remaining = max(0.0, route.gc_deadline - now)
            timer = "garbage collection in %.1fs" % remaining
        lines.append("  %s | %s" % (route, timer))
    if not snap:
        lines.append("  (empty)")
    log("\n".join(lines))


def wait_for_shutdown(state, runtime):
    deadline = time.monotonic() + runtime if runtime else float("inf")
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            log("Run time %ds reached; exiting" % runtime)
            return
        if STOP.wait(min(TABLE_REPORT_INTERVAL, remaining)):
            return
        if time.monotonic() < deadline:
            print_table(state)


def main(argv=None):
    ap = argparse.ArgumentParser(description="RIPv2 / RIPng simulator")
    ap.add_argument("-n", nargs=2, metavar=("IP0", "IP1"), help="IPv4 addresses of the two interfaces")
    ap.add_argument("-i", nargs=2, metavar=("IF0", "IF1"), help="interface names, e.g. eth0 eth1")
    ap.add_argument("-p", nargs=2, type=int, default=[24, 24], metavar=("LEN0", "LEN1"),
                    help="IPv4 prefix lengths (default 24)")
    ap.add_argument("-n6", nargs=2, metavar=("IP6_0", "IP6_1"), help="optional IPv6 addresses; enables RIPng when given")
    ap.add_argument("-p6", nargs=2, type=int, default=[64, 64], metavar=("LEN6_0", "LEN6_1"),
                    help="IPv6 prefix lengths (default 64)")
    ap.add_argument("-t", type=int, default=0, help="run seconds; 0 = daemon (OJ mode)")
    ap.add_argument("-s", type=int, default=0, help="alias of -t (legacy name)")
    ap.add_argument("--update-interval", type=int, default=DEFAULT_UPDATE_INTERVAL)
    ap.add_argument("--route-timeout", type=int, default=DEFAULT_ROUTE_TIMEOUT)
    ap.add_argument("--route-flush", type=int, default=DEFAULT_ROUTE_FLUSH)
    ap.add_argument("--poison-reverse", action="store_true", default=False,
                    help="send learned routes back as metric 16 (default: Cisco-style omission)")
    ap.add_argument("--omit-split-horizon", action="store_true", default=True,
                    help="Cisco-style omission on the incoming interface (default)")
    args = ap.parse_args(argv)

    if not args.i:
        ap.error("please provide two interface names with -i, e.g. -i eth0 eth1")
    if not args.n and not args.n6:
        ap.error("provide at least -n (IPv4) or -n6 (IPv6)")

    runtime = args.t or args.s
    if len(set(args.i)) != 2:
        ap.error("provide two distinct interfaces")
    if runtime < 0:
        ap.error("run time must be nonnegative")
    if any(not 0 <= p <= 32 for p in args.p):
        ap.error("IPv4 prefix lengths must be in 0..32")
    if any(not 0 <= p <= 128 for p in args.p6):
        ap.error("IPv6 prefix lengths must be in 0..128")

    STOP.clear()
    # Keep route timestamps comparable with Unix time while measuring elapsed
    # time on the daemon's monotonic clock, even if the system clock is adjusted.
    epoch_offset = time.time() - time.monotonic()
    state = State(max(1, args.update_interval), max(1, args.route_timeout),
                  max(1, args.route_flush), clock=lambda: epoch_offset + time.monotonic())
    state.poison_reverse = args.poison_reverse
    try:
        indexes = [socket.if_nametoindex(iface) for iface in args.i]
        for afi, addresses, prefixes in ((AFI_IP, args.n, args.p),
                                         (AFI_IP6, args.n6, args.p6)):
            if addresses is None:
                continue
            for addr, iface, prefix, ifindex in zip(addresses, args.i, prefixes, indexes):
                if afi == AFI_IP6:
                    addr = v6_unpack(v6_pack(addr))
                ep = Endpoint(afi, iface, addr, prefix, ifindex)
                state.endpoints.append(ep)
                state.local_addrs.add(addr)
                state.table.add_direct(afi, *ep.net)
    except (OSError, ValueError) as exc:
        ap.error(str(exc))

    log("=== RIP startup parameters ===")
    for ep in state.endpoints:
        log("  %-5s %-16s %s/%d" % (ep.iface, ep.addr, ep.net[0], ep.net[1]))
    log("  update interval %gs, timeout %ds, flush %ds" %
        (state.update_interval, state.table.timeout, state.table.flush))

    sockets = {}
    workers = []
    try:
        for afi in (AFI_IP, AFI_IP6):
            eps = [ep for ep in state.endpoints if ep.afi == afi]
            if not eps:
                continue
            sock, by_index = open_rx(afi, eps, state.table, state)
            sockets[afi] = sock
            workers.append(threading.Thread(
                target=rx_loop, args=(afi, sock, by_index, state.table, state), daemon=True))

        for ep in state.endpoints:
            workers.append(threading.Thread(
                target=tx_loop, args=(ep, sockets[ep.afi], state), daemon=True))
        workers.append(threading.Thread(target=aging_loop, args=(state,), daemon=True))
        for worker in workers:
            worker.start()

        log("RIP started; waiting for convergence (Ctrl+C to stop)")
        wait_for_shutdown(state, runtime)
    except KeyboardInterrupt:
        log("\nStop requested; exiting")
    except OSError as exc:
        log("[startup] %s" % exc)
        return 1
    finally:
        STOP.set()
        state.request_update()
        state.table.deadlines_changed.set()
        for sock in sockets.values():
            sock.close()
        for worker in workers:
            if worker.ident is not None:
                worker.join()
        print_table(state, "FINAL ROUTE TABLE")
    return 0


if __name__ == "__main__":
    # Use the normal shutdown path when the lab stops a daemon with SIGTERM.
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    OUTPUT = LogOutput(sys.stdout.fileno())
    try:
        sys.exit(main())
    finally:
        OUTPUT.close()
