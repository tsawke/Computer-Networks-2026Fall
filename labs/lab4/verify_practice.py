"""Reproduce the comparison using loopback-only temporary servers.

Raw sockets read until connection close, so excess bytes cannot be hidden
by an HTTP client's Content-Length handling. No external dependencies.
"""
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
import http.client
import importlib.util
import json
import shutil
import socket
import subprocess
import tempfile
import threading

ROOT = Path(__file__).resolve().parent
CASES = [
    ('full', None, 'GET', '/test_range.txt', 200, b'0123456789'),
    ('unknown_unit', 'x=0-1', 'GET', '/test_range.txt', 200, b'0123456789'),
    ('unknown_unit_oob', 'x=11-', 'GET', '/test_range.txt', 200, b'0123456789'),
    ('capital_unit', 'Bytes=0-1', 'GET', '/test_range.txt', 206, b'01'),
    ('two_bytes', 'bytes=0-1', 'GET', '/test_range.txt', 206, b'01'),
    ('unsatisfiable', 'bytes=11-', 'GET', '/test_range.txt', 416, b''),
    ('clamp_end', 'bytes=0-99', 'GET', '/test_range.txt', 206, b'0123456789'),
    ('suffix', 'bytes=-3', 'GET', '/test_range.txt', 206, b'789'),
    ('open_end', 'bytes=7-', 'GET', '/test_range.txt', 206, b'789'),
    ('reversed', 'bytes=5-2', 'GET', '/test_range.txt', 200, b'0123456789'),
    ('zero_suffix', 'bytes=-0', 'GET', '/test_range.txt', 416, b''),
    ('empty_file', 'bytes=0-1', 'GET', '/empty.txt', 416, b''),
    ('multiple_ignored', 'bytes=0-1,4-5', 'GET', '/test_range.txt', 200, b'0123456789'),
    ('malformed_ignored', 'bytes=abc', 'GET', '/test_range.txt', 200, b'0123456789'),
    ('head_ignores_range', 'bytes=0-1', 'HEAD', '/test_range.txt', 200, b''),
]


def raw_request(port, method, path, range_value):
    request = f'{method} {path} HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n'
    if range_value:
        request += f'Range: {range_value}\r\n'
    with socket.create_connection(('127.0.0.1', port), timeout=5) as sock:
        sock.sendall((request + '\r\n').encode('ascii'))
        chunks = []
        while data := sock.recv(65536):
            chunks.append(data)
    raw = b''.join(chunks)
    head, body = raw.split(b'\r\n\r\n', 1)
    lines = head.decode('iso-8859-1').split('\r\n')
    headers = dict(line.split(': ', 1) for line in lines[1:])
    return int(lines[0].split()[1]), headers, body


def check_persistent_connection(port):
    conn = http.client.HTTPConnection('127.0.0.1', port, timeout=5)
    try:
        for value, status, body in [
            ('bytes=0-1', 206, b'01'),
            (None, 200, b'0123456789'),
            ('bytes=11-', 416, b''),
            ('bytes=-3', 206, b'789'),
        ]:
            headers = {'Range': value} if value else {}
            previous = conn.sock
            conn.request('GET', '/test_range.txt', headers=headers)
            if previous is not None:
                assert conn.sock is previous, 'Connection was replaced'
            response = conn.getresponse()
            assert response.status == status
            assert response.read() == body
            assert conn.sock is not None, 'Connection did not remain open'
    finally:
        conn.close()


def main():
    results = {}
    curl_log = []
    # Keep scratch files inside the authoritative lab workspace.
    scratch = ROOT / 'work'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='range-test-', dir=scratch) as temp:
        Path(temp, 'test_range.txt').write_bytes(b'0123456789')
        Path(temp, 'empty.txt').write_bytes(b'')
        for variant in ('original', 'fixed'):
            spec = importlib.util.spec_from_file_location(variant, ROOT / f'p1_range_{variant}.py')
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            class QuietHandler(module.KeepAliveRangeHandler):
                def log_message(self, *args):
                    pass

            server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=temp))
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            port = server.server_port
            rows = []
            try:
                for name, value, method, path, expected_status, expected_body in CASES:
                    status, headers, body = raw_request(port, method, path, value)
                    passed = status == expected_status and body == expected_body
                    if variant == 'fixed':
                        assert passed, (name, status, body)
                        if method == 'GET':
                            assert int(headers['Content-Length']) == len(body)
                        if status == 416:
                            assert headers['Content-Range'] == ('bytes */0' if path == '/empty.txt' else 'bytes */10')
                        if status == 206:
                            start = b'0123456789'.index(body)
                            assert headers['Content-Range'] == f'bytes {start}-{start + len(body) - 1}/10'
                    rows.append(dict(case=name, range=value, method=method,
                                     status=status, content_range=headers.get('Content-Range'),
                                     declared_length=headers.get('Content-Length'),
                                     actual_body_length=len(body), body=body.decode('ascii'),
                                     matches_fixed_policy=passed))
                curl = shutil.which('curl.exe') or shutil.which('curl')
                assert curl, 'curl is required for the course-command checks'
                for value in (None, 'x=0-1', 'x=11-', 'Bytes=0-1', 'bytes=0-1', 'bytes=11-'):
                    args = [curl, '--noproxy', '*', '--max-time', '5', '-i', '-v']
                    if value:
                        args += ['-H', f'Range:{value}']
                    args += [f'http://127.0.0.1:{port}/test_range.txt']
                    done = subprocess.run(args, capture_output=True, text=True)
                    curl_log.append(f'=== {variant}: Range={value}; exit={done.returncode} ===\n'
                                    + done.stdout + '\n' + done.stderr)
                    assert done.returncode == 0
                if variant == 'fixed':
                    check_persistent_connection(port)
            finally:
                server.shutdown()
                server.server_close()
                thread.join()
            results[variant] = rows

    (ROOT / 'test_results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    (ROOT / 'curl_results.txt').write_text('\n\n'.join(curl_log), encoding='utf-8')
    print('Fixed server: all 15 cases passed; one connection handled 4 successive requests.')
    print('curl: 6 requests per variant completed. Tests use temporary loopback ports, not port 8000.')
    for a, b in zip(results['original'], results['fixed']):
        print(f"{a['case']:22} original={a['status']} declared={str(a['declared_length']):>4} "
              f"actual={a['actual_body_length']:2} | fixed={b['status']} actual={b['actual_body_length']:2}")


if __name__ == '__main__':
    main()
