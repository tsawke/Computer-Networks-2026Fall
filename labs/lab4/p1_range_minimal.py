"""Small-file lab version: preserve the original server structure."""
from http.server import SimpleHTTPRequestHandler
import io
import os
import re


class KeepAliveRangeHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        range_header = self.headers.get('Range')
        file_path = self.translate_path(self.path)

        if not os.path.isfile(file_path):
            return super().send_head()

        file_size = os.path.getsize(file_path)

        if self.command != 'GET' or not range_header:
            return super().send_head()

        # Only accept one byte range; unit names are case-insensitive.
        match = re.fullmatch(r'bytes=([0-9]*)-([0-9]*)',
                             range_header.strip(), re.IGNORECASE)
        if not match or not any(match.groups()):
            return super().send_head()

        try:
            first, last = match.groups()
            if first:
                start = int(first)
                end = int(last) if last else file_size - 1
                if last and end < start:
                    return super().send_head()
                end = min(end, file_size - 1)
            else:
                # bytes=-N requests the LAST N bytes.
                start = max(0, file_size - int(last))
                end = file_size - 1
        except ValueError:
            return super().send_head()

        if start >= file_size:
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{file_size}')
            self.send_header('Content-Length', '0')
            self.end_headers()
            return None

        # Read only the requested bytes BEFORE sending success headers.
        try:
            with open(file_path, 'rb') as f:
                f.seek(start)
                data = f.read(end - start + 1)
        except OSError:
            return super().send_head()

        self.send_response(206)
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', f'bytes {start}-{end}/{file_size}')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        # The inherited copyfile() reaches the end of THIS buffer,
        # which contains only the requested bytes.
        return io.BytesIO(data)


if __name__ == '__main__':
    from socketserver import TCPServer
    PORT = 8000
    with TCPServer(('', PORT), KeepAliveRangeHandler) as httpd:
        print(f'Server works on http://localhost:{PORT}', flush=True)
        httpd.serve_forever()
