from .BasicTest import BasicTest, add_case, exchange, request_bytes

class TestTask1(BasicTest):
    pass

def fragmented(t, mode):
    body = bytes(range(256)) * 32 + b"\r\n\r\n\x00tail"
    raw = request_bytes("POST", "/__check", body)
    boundary = raw.index(b"\r\n\r\n")
    cuts = [1, 5, boundary + 1, boundary + 3, boundary + 9, len(raw) - 3] if mode == 0 else [boundary + 4, boundary + 5, boundary + 501]
    t.check(exchange(raw, cuts=cuts), body=body, length=len(body), ctype="application/octet-stream")

def bad(t, raw):
    t.check(exchange(raw), 400, body=b"", length=0)
    t.ready()

def incomplete_state(t, mode):
    t.seed("A04-preserved")
    if mode == "headers":
        raw = b"POST /post HTTP/1.1\r\nHost: x\r\nContent-Length: 25\r\n"
    else:
        body = b'{"data":"new"}'
        raw = request_bytes("POST", "/post", body, [("Content-Length", str(len(body) + 1))])
    exchange(raw, half_close=mode != "disconnect", abandon=mode == "disconnect")
    t.state("A04-preserved")
    t.ready()

def malformed_preserves(t):
    t.seed("A04-preserved")
    t.check(exchange(b"POST /post HTTP/1.1\r\nHost: x\r\nContent-Length: +5\r\n\r\n"), 400)
    t.state("A04-preserved")
    t.ready()

add_case(TestTask1, "A01", "check_get", lambda t: t.ready())
add_case(TestTask1, "A01", "check_head", lambda t: t.check(t.send("HEAD", "/__check"), head=True, length=5, ctype="application/octet-stream"))
add_case(TestTask1, "A01", "check_options", lambda t: t.check(t.send("OPTIONS", "/__check"), 405, allow=["GET", "HEAD", "POST"]))
add_case(TestTask1, "A01", "unknown_0", lambda t: t.check(t.send("GET", "/"), 404))
add_case(TestTask1, "A02", "headers_1", lambda t: t.check(t.send("POST", "/__check", b"abc", [("X-First", "42"), ("HOST", "\t other-host:9999 \t"), ("cOnTeNt-LeNgTh", " 0003\t")]), body=b"abc", ctype="application/octet-stream"))
add_case(TestTask1, "A03", "echo_2", lambda t: t.check(t.send("POST", "/__check", b"one\r\ntwo\r\n\r\n\x00\xff\x80"), body=b"one\r\ntwo\r\n\r\n\x00\xff\x80", length=len(b"one\r\ntwo\r\n\r\n\x00\xff\x80"), ctype="application/octet-stream"))
add_case(TestTask1, "A03", "fragmented_0", lambda t: fragmented(t, 0))
add_case(TestTask1, "A04", "bad_message_01", lambda t: bad(t, b"GET /__check HTTP/1.1\r\n\r\n"))
for mode in ("headers", "body", "disconnect"):
    add_case(TestTask1, "A04", f"preserve_{mode}", lambda t, m=mode: incomplete_state(t, m))
add_case(TestTask1, "A04", "malformed_preserves", malformed_preserves)
