"""Transcribed from the supplied slide; original behavior preserved."""
from http.server import SimpleHTTPRequestHandler
import os


class KeepAliveRangeHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        range_header = self.headers.get('Range')
        file_path = self.translate_path(self.path)

        if not os.path.isfile(file_path):
            return super().send_head()

        file_size = os.path.getsize(file_path)

        if not range_header:
            self.response_type = 'full'
            return super().send_head()

        try:
            range_str = range_header.strip().split('=')[1]
            start, end = range_str.split('-')
            start = int(start) if start else 0
            end = int(end) if end else file_size - 1

            if start >= file_size or end >= file_size:
                self.send_response(416)
                self.send_header('Content-Range', f'bytes */{file_size}')
                self.end_headers()
                return None

            self.send_response(206)
            self.send_header('Accept-Ranges', 'bytes')
            self.send_header('Content-Range', f'bytes {start}-{end}/{file_size}')
            self.send_header('Content-Length', str(end - start + 1))
            self.end_headers()

            f = open(file_path, 'rb')
            f.seek(start)
            return f
        except Exception as e:
            return super().send_head()


if __name__ == '__main__':
    from socketserver import TCPServer
    PORT = 8000
    with TCPServer(('', PORT), KeepAliveRangeHandler) as httpd:
        print(f'Server works on http://localhost:{PORT}', flush=True)
        httpd.serve_forever()
