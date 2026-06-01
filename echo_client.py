import socket

HOST = "127.0.0.1"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

while True:
    message = input("Enter message: ")

    if message.lower() == "quit":
        break

    client_socket.sendall(message.encode())

    data = client_socket.recv(1024)
    print(f"Server echoed: {data.decode()}")

client_socket.close()