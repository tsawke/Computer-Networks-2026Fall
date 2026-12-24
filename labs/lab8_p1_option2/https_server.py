
import http.server
import ssl
import os
import sys

# 配置参数

PORT = 4443
CERT_FILE = "cert.pem"
KEY_FILE = "key.pem"
TEXT_CONTENT = "Hello, this is a secure test file from Python HTTPS Server.\nTLS 1.3 Handshake Analysis Demo."

def create_test_file():
    """创建一个用于下载的测试文本文件"""
    with open("test.txt", "w") as f:
        f.write(TEXT_CONTENT)
    print(f"[Info] Created test.txt with content:\n{TEXT_CONTENT}")

class SimpleHTTPSHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # 自定义日志格式，方便观察
        print(f"[Server Log] {self.client_address[0]} - {format % args}")

def run_server():
    # 确保测试文件存在
    if not os.path.exists("Alice.txt"):
        create_test_file()
    
    # 检查证书文件是否存在
    if not os.path.exists(CERT_FILE) or not os.path.exists(KEY_FILE):
        print(f"[Error] Certificate files ({CERT_FILE}, {KEY_FILE}) not found.")
        print("Please generate them using: openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes -subj '/CN=localhost'")
        sys.exit(1)

    server_address = ('', PORT)
    httpd = http.server.HTTPServer(server_address, SimpleHTTPSHandler)
    
    # 创建 SSL 上下文
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=CERT_FILE, keyfile=KEY_FILE)
    
    # 包裹 socket
    httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
    
    print(f"[Start] Serving HTTPS on port {PORT}...")
    print(f"[Info] URL: https://localhost:{PORT}/test.txt")
    print("[Info] Press Ctrl+C to stop.")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[Stop] Server stopped.")
        httpd.server_close()

if __name__ == "__main__":
    run_server()
