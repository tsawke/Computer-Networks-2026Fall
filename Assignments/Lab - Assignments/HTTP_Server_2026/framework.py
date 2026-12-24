"""HTTP/1.1 course framework. Complete the marked TODO sections."""
import re
import socket
import traceback
from pathlib import Path
from typing import NamedTuple, Callable

import config


class HTTPHeader(NamedTuple):
    name: str
    value: str


class BadRequest(Exception):
    """A malformed request that requires a 400 response."""


class IncompleteRequest(Exception):
    """EOF before the complete request; never dispatch this request."""


class HTTPRequest:
    def __init__(self, rsocket):
        self.socket = rsocket
        self.headers = []
        self.method = ""
        self.request_target = ""
        self.http_version = ""
        self.body_length = 0
        self.buffer = bytearray()

    def read_headers(self):
        # BEGIN TODO T1_HEADERS
        # Task 1: Read and parse the request headers from self.socket; no return value is required.
        # Set method, request_target, http_version, headers, and body_length; keep any body bytes in buffer.
        # Use HTTPHeader, the limits in config, BadRequest, and IncompleteRequest as specified.
        while True:
            end = self.buffer.find(b"\r\n\r\n")
            if end != -1:
                if end + 4 > config.HEADER_LIMIT:
                    raise BadRequest("headers are too large")
                break
            if len(self.buffer) >= config.HEADER_LIMIT:
                raise BadRequest("headers are too large")
            chunk = self.socket.recv(4096)
            if not chunk:
                raise IncompleteRequest("incomplete headers")
            self.buffer.extend(chunk)

        lines = bytes(self.buffer[:end]).decode("iso-8859-1").split("\r\n")
        del self.buffer[:end + 4]
        parts = lines[0].split(" ")
        if len(parts) != 3 or not all(parts) or parts[2] != "HTTP/1.1":
            raise BadRequest("invalid request line")
        self.method, self.request_target, self.http_version = parts
        for line in lines[1:]:
            if ":" not in line:
                raise BadRequest("invalid header field")
            name, value = line.split(":", 1)
            if not re.fullmatch(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+", name):
                raise BadRequest("invalid header name")
            self.headers.append(HTTPHeader(name, value.strip(" \t")))

        if not self.get_header("Host"):
            raise BadRequest("missing or empty Host")
        length = self.get_header("Content-Length")
        if length is not None:
            if not re.fullmatch(r"[0-9]+", length):
                raise BadRequest("invalid Content-Length")
            # Remove leading zeros before conversion, including very long ones.
            length = length.lstrip("0") or "0"
            if len(length) > len(str(config.BODY_LIMIT)):
                raise BadRequest("body is too large")
            self.body_length = int(length)
            if self.body_length > config.BODY_LIMIT:
                raise BadRequest("body is too large")
        # END TODO T1_HEADERS

    def get_header(self, key):
        # BEGIN TODO T1_LOOKUP
        # Task 1: Look up key in self.headers using a case-insensitive field-name comparison.
        # Return the field value as str, or None if the field is absent.
        for header in self.headers:
            if header.name.lower() == key.lower():
                return header.value
        return None
        # END TODO T1_LOOKUP

    def read_message_body(self) -> bytes:
        # BEGIN TODO T1_BODY
        # Task 1: Read the complete body using self.socket, self.buffer, and self.body_length; return bytes.
        # Include buffered bytes, handle an empty body, and raise IncompleteRequest on premature EOF.
        while len(self.buffer) < self.body_length:
            chunk = self.socket.recv(self.body_length - len(self.buffer))
            if not chunk:
                raise IncompleteRequest("incomplete body")
            self.buffer.extend(chunk)
        body = bytes(self.buffer[:self.body_length])
        del self.buffer[:self.body_length]
        return body
        # END TODO T1_BODY


REASONS = {200: "OK", 206: "Partial Content", 400: "Bad Request",
           404: "Not Found", 405: "Method Not Allowed", 416: "Range Not Satisfiable"}


class HTTPResponse:
    def __init__(self, wsocket):
        self.socket = wsocket
        self.http_version = "HTTP/1.1"
        self.status_code = 400
        self.reason = REASONS[400]
        self.headers = []
        self.body = b""

    def add_header(self, name, value):
        # Replace any existing field with the same name.
        self.headers = [h for h in self.headers if h.name.lower() != name.lower()]
        self.headers.append(HTTPHeader(name, str(value)))

    def set_content(self, status, content=b"", content_type=None, head=False):
        """Set the response content; HEAD retains the GET content length."""
        self.status_code, self.reason = status, REASONS[status]
        self.headers = []
        self.add_header("Content-Length", len(content))
        if content_type is not None:
            self.add_header("Content-Type", content_type)
        self.body = b"" if head else content

    def write_all(self):
        # BEGIN TODO T1_WRITE
        # Task 1: Send self.http_version, status_code, reason, headers, and body through self.socket.
        # Format and send the complete HTTP response as specified; body is already empty for HEAD.
        # Use add_header as needed. No return value is required.
        self.add_header("Connection", "close")
        if not any(header.name.lower() == "content-length" for header in self.headers):
            self.add_header("Content-Length", len(self.body))
        lines = [f"{self.http_version} {self.status_code} {self.reason}"]
        lines.extend(f"{header.name}: {header.value}" for header in self.headers)
        message = ("\r\n".join(lines) + "\r\n\r\n").encode("iso-8859-1")
        self.socket.sendall(message + self.body)
        # END TODO T1_WRITE


class Route(NamedTuple):
    path: str
    allowed_methods: list
    handler: Callable


class HTTPServer:
    """Manage configuration, resource paths, routing, and client connections."""
    def __init__(self, listen_port=config.LISTEN_PORT,
                 listen_addr=config.LISTEN_HOST, server_path=config.SERVER_ROOT,
                 client_timeout=config.CLIENT_TIMEOUT):
        self.listen_addr = listen_addr
        self.listen_port = listen_port
        self.host = f"{listen_addr}:{listen_port}"
        self.server_path = Path(server_path).resolve()
        self.client_timeout = client_timeout
        self.listen_socket = None
        self.router = []
        self.task3_data = ""

    def register_handler(self, path, handler, allowed_methods=None):
        self.router.append(Route(path, list(allowed_methods or ["GET", "HEAD", "POST"]), handler))

    def __match_route__(self, path):
        for route in self.router:
            if path == route.path or (route.path == "/data" and path.startswith("/data/")):
                return route
        return None

    def resource_path(self, target):
        """Resolve an ordinary file directly inside the resource root; reject symlinks."""
        if not target.startswith("/data/"):
            return None
        name = target[len("/data/"):]
        if name in ("", ".", "..") or not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
            return None
        path = self.server_path / name
        try:
            # Windows lookup is case-insensitive; the assignment's URL is not.
            if name not in {entry.name for entry in self.server_path.iterdir()}:
                return None
            if path.is_symlink() or path.resolve().parent != self.server_path or not path.is_file():
                return None
        except OSError:
            return None
        return path

    def __client_run__(self, client_socket, source_address):
        response = HTTPResponse(client_socket)
        try:
            request = HTTPRequest(client_socket)
            request.read_headers()
            route = self.__match_route__(request.request_target)
            if route is None or request.method not in route.allowed_methods:
                # Even rejected routes must not process an incomplete request.
                request.read_message_body()
                response.set_content(404 if route is None else 405)
                if route is not None:
                    response.add_header("Allow", ", ".join(route.allowed_methods))
            else:
                route.handler(self, request, response)
            response.write_all()
        except BadRequest:
            response.set_content(400)
            try:
                response.write_all()
            except OSError:
                pass
        except (IncompleteRequest, OSError):
            # EOF, peer reset, timeout and failed writes affect only this client.
            pass
        except Exception:
            traceback.print_exc()
        finally:
            client_socket.close()

    def run(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            self.listen_socket = listener
            if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
                listener.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            else:
                listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            listener.bind((self.listen_addr, self.listen_port))
            self.listen_port = listener.getsockname()[1]
            self.host = f"{self.listen_addr}:{self.listen_port}"
            listener.listen()
            print(f"Listening on {self.host}; root={self.server_path}", flush=True)
            while True:
                client, source = listener.accept()
                client.settimeout(self.client_timeout)
                self.__client_run__(client, source)
