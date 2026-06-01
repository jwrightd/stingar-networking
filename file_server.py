import os
import socket

HOST = "127.0.0.1"
PORT = 5002
FILES_DIR = "server_files"


def recv_line(sock):
    data = b""

    while not data.endswith(b"\n"):
        chunk = sock.recv(1)

        if not chunk:
            break

        data += chunk

    return data.decode().strip()


def send_file(client_socket, filename):
    safe_filename = os.path.basename(filename)
    filepath = os.path.join(FILES_DIR, safe_filename)

    if not os.path.exists(filepath):
        client_socket.sendall(b"ERROR File not found\n")
        return

    filesize = os.path.getsize(filepath)

    client_socket.sendall(f"OK {filesize}\n".encode())

    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(4096)

            if not chunk:
                break

            client_socket.sendall(chunk)


def main():
    os.makedirs(FILES_DIR, exist_ok=True)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"File server listening on {HOST}:{PORT}")
    print(f"Serving files from ./{FILES_DIR}")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Connected by {client_address}")

        filename = recv_line(client_socket)
        print(f"Client requested: {filename}")

        send_file(client_socket, filename)

        client_socket.close()


if __name__ == "__main__":
    main()