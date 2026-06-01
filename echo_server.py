import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))

server_socket.listen()

print(f"Echo server listening on {HOST}:{PORT}")

while True:
    client_socket, client_address = server_socket.accept()
    print(f"Connected by {client_address}")

    while True:
        data = client_socket.recv(1024)

        if not data:
            break

        print(f"Received: {data.decode()}")
        client_socket.sendall(data)

    client_socket.close()
    print(f"Disconnected: {client_address}")