import socket
import threading

HOST = "127.0.0.1"
PORT = 5001

clients = []
clients_lock = threading.Lock()


def broadcast(message, sender_socket):
    with clients_lock:
        for client in clients:
            if client != sender_socket:
                try:
                    client.sendall(message)
                except OSError:
                    pass


def handle_client(client_socket, client_address):
    print(f"New connection from {client_address}")

    with clients_lock:
        clients.append(client_socket)

    try:
        while True:
            data = client_socket.recv(1024)

            if not data:
                break

            message = f"{client_address}: {data.decode()}".encode()
            broadcast(message, client_socket)

    finally:
        with clients_lock:
            if client_socket in clients:
                clients.remove(client_socket)

        client_socket.close()
        print(f"Connection closed from {client_address}")


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print(f"Chat server listening on {HOST}:{PORT}")

    while True:
        client_socket, client_address = server_socket.accept()

        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address),
            daemon=True
        )

        thread.start()


if __name__ == "__main__":
    main()