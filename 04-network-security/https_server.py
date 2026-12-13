import ssl
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

BASE_DIR = Path(__file__).resolve().parent

HOST = "127.0.0.1"
PORT = 8443


class NovaTelHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path != "/status":
            self.send_error(404)
            return

        body = b"NovaTel Lab: Service Operational"

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.minimum_version = ssl.TLSVersion.TLSv1_2

context.load_cert_chain(
    certfile=str(BASE_DIR / "cert.pem"),
    keyfile=str(BASE_DIR / "key.pem")
)

server = HTTPServer((HOST, PORT), NovaTelHandler)

server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)

print("=== NovaTel HTTPS Lab ===")
print(f"Server: https://{HOST}:{PORT}")
print("Endpoint: /status")
print("Minimum TLS version: 1.2")
print("Scope: Local loopback only")
print("Press Ctrl+C to stop")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server.server_close()