from .BasicTest import BasicTest, add_case

class TestTask2(BasicTest):
    pass

def get(t, name):
    expected = t.file(name)
    t.check(t.send("GET", "/data/" + name), body=expected, length=len(expected))

def mime(t, name, media_type):
    t.check(t.send("GET", "/data/" + name), length=len(t.file(name)), ctype=media_type)

def head(t, name, media_type):
    get_fields, _ = t.check(t.send("GET", "/data/" + name), body=t.file(name), ctype=media_type)
    head_fields, _ = t.check(t.send("HEAD", "/data/" + name), head=True, length=len(t.file(name)), ctype=media_type)
    t.same_content_type(get_fields, head_fields)

for i, (name, media) in enumerate([("sample.txt", "text/plain"), ("index.html", "text/html"), ("main.js", ("application/javascript", "text/javascript")), ("test.jpg", "image/jpeg")]):
    add_case(TestTask2, "B01", f"file_{i:02}", lambda t, n=name: get(t, n))
    add_case(TestTask2, "B02", f"mime_{i:02}", lambda t, n=name, m=media: mime(t, n, m))
add_case(TestTask2, "B01", "file_05", lambda t: get(t, "binary.bin"))
add_case(TestTask2, "B03", "head_00", lambda t: head(t, "sample.txt", "text/plain"))
add_case(TestTask2, "B04", "empty_GET", lambda t: t.check(t.send("GET", "/data/empty.bin"), length=0, body=b""))
add_case(TestTask2, "B04", "missing_HEAD", lambda t: t.check(t.send("HEAD", "/data/missing_priority.txt"), 404, head=True))
add_case(TestTask2, "B04", "method_OPTIONS", lambda t: t.check(t.send("OPTIONS", "/data/sample.txt"), 405, allow=["GET", "HEAD"]))
add_case(TestTask2, "B04", "route_02", lambda t: t.check(t.send("GET", "/data/"), 404))
