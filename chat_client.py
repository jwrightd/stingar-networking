import socket
import threading

HOST = "127.0.0.1"
PORT = 5001


def receive_messages(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                break

            print("\n" + data.decode())
        except OSError:
            break


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    receiver_thread = threading.Thread(
        target=receive_messages,
        args=(client_socket,),
        daemon=True
    )

    receiver_thread.start()

    print("Connected to chat. Type messages. Type 'quit' to exit.")

    while True:
        message = input("> ")

        if message.lower() == "quit":
            break

        client_socket.sendall(message.encode())

    client_socket.close()


if __name__ == "__main__":
    main()