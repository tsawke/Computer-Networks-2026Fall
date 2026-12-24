"""TCP client and HTTP response assertions for the public tests."""
import json
import re
import socket
import time
import unittest
from pathlib import Path
from urllib.parse import urlsplit

SETTINGS = {"base_url": "http://127.0.0.1:8080", "data_dir": Path("data"),
            "timeout": 3.0, "read_timeout": 3.0}


def target():
    url = urlsplit(SETTINGS["base_url"])
    if url.scheme != "http" or not url.hostname or url.path not in ("", "/") or url.query or url.fragment:
        raise ValueError("base-url must be an HTTP origin")
    return url.hostname, url.port or 80, url.netloc


def request_bytes(method, path, body=b"", headers=None):
    fields = [("Host", target()[2]), ("Connection", "close")]
    if method == "POST":
        fields.append(("Content-Length", str(len(body))))
    for key, value in headers or []:
        fields = [(k, v) for k, v in fields if k.lower() != key.lower()]
        fields.append((key, value))
    head = f"{method} {path} HTTP/1.1\r\n" + "".join(f"{k}: {v}\r\n" for k, v in fields) + "\r\n"
    return head.encode("iso-8859-1") + body


def exchange(raw, cuts=(), half_close=False, abandon=False):
    """Send batches, then read to EOF (including extra bytes on HEAD)."""
    host, port, _ = target()
    deadline = time.monotonic() + SETTINGS["timeout"]
    def remaining():
        value = deadline - time.monotonic()
        if value <= 0:
            raise TimeoutError("request total deadline exceeded")
        return min(value, SETTINGS["read_timeout"])
    with socket.create_connection((host, port), timeout=remaining()) as sock:
        offset = 0
        for end in list(cuts) + [len(raw)]:
            if end > offset:
                sock.settimeout(remaining())
                sock.sendall(raw[offset:end])
                offset = end
                if end != len(raw):
                    time.sleep(0.002)
        if abandon:
            return b""
        if half_close:
            sock.shutdown(socket.SHUT_WR)
        chunks = []
        size = 0
        while True:
            sock.settimeout(remaining())
            block = sock.recv(65536)
            if not block:
                return b"".join(chunks)
            chunks.append(block)
            size += len(block)
            if size > 2 * 1024 * 1024:
                raise AssertionError("response exceeds test safety bound")


def parse_response(raw):
    if b"\r\n\r\n" not in raw:
        raise AssertionError(f"missing CRLF header terminator: {raw[:160]!r}")
    head, body = raw.split(b"\r\n\r\n", 1)
    lines = head.decode("iso-8859-1").split("\r\n")
    match = re.fullmatch(r"HTTP/1\.1 ([0-9]{3}) ([\t\x20-\x7e\x80-\xff]*)", lines[0])
    if not match:
        raise AssertionError(f"invalid status line: {lines[0]!r}")
    fields = {}
    for line in lines[1:]:
        if ":" not in line or "\n" in line or "\r" in line:
            raise AssertionError(f"invalid header line: {line!r}")
        name, value = line.split(":", 1)
        if not re.fullmatch(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+", name):
            raise AssertionError(f"invalid header name: {name!r}")
        fields.setdefault(name.lower(), []).append(value.strip(" \t"))
    return int(match[1]), fields, body


def add_case(cls, group, name, action):
    """Register one test case as a unittest method."""
    def test(self):
        action(self)
    test.__name__ = f"test_{group}_{name}"
    test.group = group
    setattr(cls, test.__name__, test)


def content_type_semantics(value):
    """Normalize the permitted MIME parameters, without accepting unknown ones."""
    pieces = [piece.strip(" \t") for piece in value.split(";")]
    media = pieces[0].lower()
    if not re.fullmatch(r"[a-z0-9!#$&^_.+-]+/[a-z0-9!#$&^_.+-]+", media):
        raise AssertionError(f"invalid media type: {value!r}")
    params = []
    for piece in pieces[1:]:
        match = re.fullmatch(r'charset[ \t]*=[ \t]*(?:utf-8|"utf-8")', piece, re.I)
        if not match or media not in ("text/plain", "text/html", "text/javascript",
                                      "application/javascript", "application/json"):
            raise AssertionError(f"unsupported Content-Type parameter: {value!r}")
        params.append(("charset", "utf-8"))
    return media, tuple(sorted(params))


class BasicTest(unittest.TestCase):
    maxDiff = 1200

    def send(self, method, path, body=b"", headers=None, **transport):
        raw = request_bytes(method, path, body, headers)
        try:
            return exchange(raw, **transport)
        except (OSError, AssertionError) as exc:
            raise AssertionError(f"{method} {path} headers={headers!r}, body_length={len(body)}: {exc}") from exc

    def one(self, fields, name):
        values = fields.get(name.lower(), [])
        self.assertEqual(len(values), 1, f"expected exactly one {name}: {values!r}")
        return values[0]

    def same_content_type(self, get_fields, head_fields):
        self.assertEqual(content_type_semantics(self.one(get_fields, "content-type")),
                         content_type_semantics(self.one(head_fields, "content-type")))

    def check(self, raw, status=200, body=None, length=None, ctype=None,
              head=False, content_range=None, allow=None):
        actual, fields, payload = parse_response(raw)
        self.assertEqual(actual, status, f"status: expected {status}, got {actual}; {raw[:240]!r}")
        declared = self.one(fields, "content-length")
        self.assertRegex(declared, r"^[0-9]+$")
        self.assertEqual(self.one(fields, "connection").lower(), "close")
        self.assertNotIn("transfer-encoding", fields)
        if head:
            self.assertEqual(payload, b"", "HEAD must send zero body bytes on the wire")
        else:
            self.assertEqual(int(declared), len(payload), "Content-Length must equal wire bytes")
        if status >= 400:
            self.assertEqual(payload, b"")
            self.assertEqual(int(declared), 0)
        if length is not None:
            self.assertEqual(int(declared), length, "declared representation length")
        if body is not None:
            self.assertEqual(payload, body, "response body bytes differ")
        if content_range is None:
            self.assertNotIn("content-range", fields, "unexpected Content-Range")
        else:
            value = self.one(fields, "content-range")
            # Content-Range unit is case-insensitive; compare numeric semantics.
            def cr(v):
                m = re.fullmatch(r"bytes[ \t]+(?:(\d+)-(\d+)|\*)/(\d+)", v, re.I)
                self.assertIsNotNone(m, f"invalid Content-Range: {v!r}")
                return tuple(int(x) if x is not None else None for x in m.groups())
            self.assertEqual(cr(value), cr(content_range))
        if ctype is not None:
            value = self.one(fields, "content-type")
            media, _ = content_type_semantics(value)
            accepted = ctype if isinstance(ctype, tuple) else (ctype,)
            self.assertIn(media, accepted)
        if allow is not None:
            self.assertIn("allow", fields, "missing Allow")
            values = set()
            for line in fields["allow"]:
                for item in line.split(","):
                    method = item.strip(" \t")
                    if not method:  # HTTP list fields permit empty list elements.
                        continue
                    self.assertRegex(method, r"^[!#$%&'*+.^_`|~0-9A-Za-z-]+$")
                    values.add(method)
            self.assertEqual(values, set(allow))
        return fields, payload

    def ready(self):
        self.check(self.send("GET", "/__check"), body=b"ready", length=5, ctype="application/octet-stream")

    def post(self, value, headers=None):
        raw = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        return self.send("POST", "/post", raw, headers or [("Content-Type", "application/json")])

    def state(self, expected):
        fields, body = self.check(self.send("GET", "/post"), ctype="application/json")
        self.assertEqual(json.loads(body.decode("utf-8")), {"data": expected})
        return fields, body

    def seed(self, value="sentinel-keep"):
        self.check(self.post({"data": value}), body=b"", length=0)

    def file(self, name):
        return (Path(SETTINGS["data_dir"]) / name).read_bytes()
