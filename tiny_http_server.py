import socket

HOST = "127.0.0.1"
PORT = 8080


def handle_request(request):
    lines = request.split("\r\n")
    request_line = lines[0]

    print("Request line:", request_line)

    parts = request_line.split()

    if len(parts) < 3:
        return make_response(400, "Bad Request", "Invalid HTTP request")

    method, path, version = parts

    if method != "GET":
        return make_response(405, "Method Not Allowed", "Only GET is supported")

    if path == "/":
        body = """
        <html>
            <head><title>Tiny HTTP Server</title></head>
            <body>
                <h1>Hello from your Python HTTP server!</h1>
                <p>This response came from a raw socket.</p>
            </body>
        </html>
        """
        return make_response(200, "OK", body, content_type="text/html")

    elif path == "/api/message":
        body = '{"message": "Hello from the backend API"}'
        return make_response(200, "OK", body, content_type="application/json")

    else:
        return make_response(404, "Not Found", "Page not found")


def make_response(status_code, status_text, body, content_type="text/plain"):
    body_bytes = body.encode()

    response = (
        f"HTTP/1.1 {status_code} {status_text}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"Content-Length: {len(body_bytes)}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    ).encode() + body_bytes

    return response


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"Tiny HTTP server running at http://{HOST}:{PORT}")

    while True:
        client_socket, client_address = server_socket.accept()

        request_bytes = client_socket.recv(4096)
        request = request_bytes.decode(errors="replace")

        response = handle_request(request)

        client_socket.sendall(response)
        client_socket.close()


if __name__ == "__main__":
    main()