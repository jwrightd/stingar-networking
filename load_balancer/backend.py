from http.server import BaseHTTPRequestHandler, HTTPServer
import sys

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        server_name = sys.argv[1]
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(f"Hello from {server_name}\n".encode())

if __name__ == "__main__":
    port = int(sys.argv[2])
    server = HTTPServer(("localhost", port), Handler)
    print(f"{sys.argv[1]} running on port {port}")
    server.serve_forever()
    
    