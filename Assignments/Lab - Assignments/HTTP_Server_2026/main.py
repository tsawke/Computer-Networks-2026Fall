"""CS305 HW1: HTTP server."""
import argparse
import json
import re
import sys

import config
from framework import HTTPRequest, HTTPResponse, HTTPServer


def check_handler(server: HTTPServer, request: HTTPRequest, response: HTTPResponse):
    """Framework-provided endpoint, using the shared Task 1 methods."""
    body = request.read_message_body() if request.method == "POST" else b"ready"
    response.set_content(200, body, "application/octet-stream", request.method == "HEAD")


def parse_range(value, length):
    # BEGIN TODO T4_RANGE
    # Task 4: Parse the Range field value (or None) for a file of length bytes.
    # Return None for an ordinary GET, or (status, start, end) for a range response.
    # Follow the precedence rules in Section 4.1. Returning None allows Task 2 to be completed first.
    if value is None:
        return None
    match = re.fullmatch(r"bytes=([0-9]+)-([0-9]*)", value, re.IGNORECASE)
    if match is None:
        return None
    start = int(match.group(1).lstrip("0") or "0")
    end = int(match.group(2).lstrip("0") or "0") if match.group(2) else None
    if end is not None and start > end:
        return None
    if start >= length:
        return 416, None, None
    return 206, start, length - 1 if end is None else min(end, length - 1)
    # END TODO T4_RANGE


def task2_data_handler(server: HTTPServer, request: HTTPRequest, response: HTTPResponse):
    """Tasks 2/4: static GET/HEAD and single ranges, after safe resource lookup."""
    path = server.resource_path(request.request_target)
    if path is None:
        response.set_content(404)
        return
    # BEGIN TODO T2_T4_FILE
    # Task 2: Handle file GET/HEAD requests using the validated path above.
    # Read the file as bytes; use response.set_content/add_header to set the required type and length.
    # Task 4: Use parse_range to implement range responses and Content-Range. Ignore Range for HEAD.
    content = path.read_bytes()
    content_type = {
        ".txt": "text/plain",
        ".html": "text/html",
        ".js": "application/javascript",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }.get(path.suffix, "application/octet-stream")
    length = len(content)
    requested_range = (parse_range(request.get_header("Range"), length)
                       if request.method == "GET" else None)
    if requested_range is None:
        response.set_content(200, content, content_type, request.method == "HEAD")
        return
    status, start, end = requested_range
    if status == 416:
        response.set_content(416)
        response.add_header("Content-Range", f"bytes */{length}")
        return
    response.set_content(206, content[start:end + 1], content_type)
    response.add_header("Content-Range", f"bytes {start}-{end}/{length}")
    # END TODO T2_T4_FILE


def task3_json_handler(server: HTTPServer, request: HTTPRequest, response: HTTPResponse):
    # BEGIN TODO T3_JSON
    # Task 3: Update response for GET, HEAD, and POST; no return value is required.
    # Read bytes with request.read_message_body(), validate JSON, and maintain server.task3_data.
    # Preserve the stored value after an invalid submission. Use response.set_content as needed.
    if request.method == "POST":
        body = request.read_message_body()
        try:
            submission = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            response.set_content(400)
            return
        if not isinstance(submission, dict) or not isinstance(submission.get("data"), str):
            response.set_content(400)
            return
        server.task3_data = submission["data"]
        response.set_content(200)
        return
    content = json.dumps({"data": server.task3_data}, ensure_ascii=False,
                         separators=(",", ":")).encode("utf-8")
    response.set_content(200, content, "application/json", request.method == "HEAD")
    # END TODO T3_JSON


def build_server(args):
    server = HTTPServer(args.port, args.host, args.root, args.client_timeout)
    server.register_handler("/__check", check_handler, ["GET", "HEAD", "POST"])
    server.register_handler("/data", task2_data_handler, ["GET", "HEAD"])
    server.register_handler("/post", task3_json_handler, ["GET", "HEAD", "POST"])
    return server


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default=config.LISTEN_HOST)
    parser.add_argument("--port", type=int, default=config.LISTEN_PORT)
    parser.add_argument("--root", default=config.SERVER_ROOT)
    parser.add_argument("--client-timeout", type=float, default=config.CLIENT_TIMEOUT,
                        help="Development idle-client timeout; not an OJ limit")
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535 or args.client_timeout <= 0:
        parser.error("port must be 0..65535 and client-timeout must be positive")
    try:
        build_server(args).run()
    except KeyboardInterrupt:
        return 0
    except OSError as exc:
        print(f"Cannot start server: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
