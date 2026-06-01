from http.server import BaseHTTPRequestHandler, HTTPServer
import itertools
import urllib.request

BACKENDS = [
    "http://localhost:9001",
    "http://localhost:9002",
    "http://localhost:9003",
]

backend_cycle = itertools.cycle(BACKENDS)

class LoadBalancerHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        backend = next(backend_cycle)
        target_url = backend + self.path

        try:
            with urllib.request.urlopen(target_url) as response:
                body = response.read()
                status = response.status
                headers = response.headers

            self.send_response(status)
            self.send_header("Content-type", headers.get("Content-type", "text/plain"))
            self.end_headers()
            self.wfile.write(body)

            print(f"Forwarded {self.path} to {backend}")

        except Exception as e:
            self.send_response(502)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(f"Bad Gateway: {e}\n".encode())

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), LoadBalancerHandler)
    print("Load balancer running on http://localhost:8000")
    server.serve_forever()