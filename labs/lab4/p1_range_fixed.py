"""Practice 1: a small, single-byte-range static-file server.

Policy: ignore unknown units, malformed ranges, and multiple ranges (200).
Conditional requests use the standard handler without range processing.
Run from the directory containing test_range.txt. Python standard library only.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
import re


class KeepAliveRangeHandler(SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def send_head(self):
        # A handler can process multiple requests on one connection.
        self.remaining = None
        range_header = self.headers.get('Range')
        file_path = self.translate_path(self.path)

        # Range is defined for GET. For this exercise, ignore ranges on
        # conditional requests rather than implement validators incompletely.
        conditional = any(self.headers.get(name) is not None for name in (
            'If-Range', 'If-Match', 'If-None-Match',
            'If-Modified-Since', 'If-Unmodified-Since',
        ))
        if (self.command != 'GET' or not range_header or conditional
                or not os.path.isfile(file_path)):
            return super().send_head()

        match = re.fullmatch(r'bytes=([0-9]*)-([0-9]*)',
                             range_header.strip(), re.IGNORECASE)
        if not match or not any(match.groups()):
            return super().send_head()

        first, last = match.groups()
        try:
            start = int(first) if first else None
            end = int(last) if last else None
        except ValueError:
            return super().send_head()

        # A reversed interval is malformed. Our policy is to ignore it.
        if start is not None and end is not None and start > end:
            return super().send_head()

        # Open and seek BEFORE sending success headers.
        try:
            f = open(file_path, 'rb')
        except OSError:
            self.send_error(404, 'File not found')
            return None

        try:
            size = os.fstat(f.fileno()).st_size
            if start is None:
                # bytes=-N means the LAST N bytes, not bytes 0 through N.
                suffix_length = end
                start = max(0, size - suffix_length)
                end = size - 1
                unsatisfiable = size == 0 or suffix_length == 0
            else:
                unsatisfiable = start >= size
                end = size - 1 if end is None else min(end, size - 1)

            if unsatisfiable:
                f.close()
                self.send_response(416)
                self.send_header('Content-Range', f'bytes */{size}')
                self.send_header('Content-Length', '0')
                self.end_headers()
                return None

            f.seek(start)
        except OSError:
            f.close()
            self.send_error(500, 'Cannot read file')
            return None

        self.remaining = end - start + 1
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(file_path))
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(self.remaining))
        self.end_headers()
        return f

    def copyfile(self, source, outputfile):
        if self.remaining is None:
            return super().copyfile(source, outputfile)
        while self.remaining > 0:
            chunk = source.read(min(64 * 1024, self.remaining))
            if not chunk:
                self.close_connection = True
                break
            outputfile.write(chunk)
            self.remaining -= len(chunk)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8000), KeepAliveRangeHandler) as httpd:
        print('Server works on http://localhost:8000 (single byte ranges)', flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
