from .BasicTest import BasicTest, add_case, exchange, request_bytes

class TestTask3(BasicTest):
    pass

def valid(t, obj, media_type):
    t.seed("before-valid")
    t.check(t.post(obj, [("Content-Type", media_type)]), body=b"", length=0)
    t.state(obj["data"])

def overwrite(t):
    for value in ("first", "second", ""):
        t.seed(value)
        t.state(value)
        t.state(value)

def head(t, value):
    t.seed(value)
    fields, body = t.state(value)
    h, _ = t.check(t.send("HEAD", "/post"), head=True, length=len(body), ctype="application/json")
    t.same_content_type(fields, h)
    t.state(value)

def rejected(t, body):
    t.seed()
    t.check(t.send("POST", "/post", body, [("Content-Type", "application/json")]), 400, body=b"", length=0)
    t.state("sentinel-keep")
    t.ready()

def short_submission(t, half, complete_json_prefix):
    t.seed()
    body = b'{"data":"must-not-commit"}' if complete_json_prefix else b'{"data":"partial'
    raw = request_bytes("POST", "/post", body, [("Content-Type", "application/json"),
                                                ("Content-Length", str(len(body) + 10))])
    exchange(raw, half_close=half, abandon=not half)
    t.state("sentinel-keep")
    t.ready()

add_case(TestTask3, "C01", "valid_1_0", lambda t: valid(t, {"data": "replacement", "extra": 123}, "application/json"))
add_case(TestTask3, "C02", "overwrite_connections", overwrite)
add_case(TestTask3, "C02", "head_2", lambda t: head(t, "中文\n\u0000emoji😀"))
add_case(TestTask3, "C03", "string_1", lambda t: valid(t, {"data": "中文"}, "application/json"))
add_case(TestTask3, "C03", "invalid_01", lambda t: rejected(t, b"{"))
add_case(TestTask3, "C03", "invalid_11", lambda t: rejected(t, b'{"data":12}'))
add_case(TestTask3, "C03", "incomplete_1_1", lambda t: short_submission(t, True, True))
