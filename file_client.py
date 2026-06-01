import socket

HOST = "127.0.0.1"
PORT = 5002


def recv_line(sock):
    data = b""

    while not data.endswith(b"\n"):
        chunk = sock.recv(1)

        if not chunk:
            break

        data += chunk

    return data.decode().strip()


def main():
    filename = input("File to download: ")

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    client_socket.sendall((filename + "\n").encode())

    response = recv_line(client_socket)

    if response.startswith("ERROR"):
        print(response)
        client_socket.close()
        return

    _, filesize_string = response.split()
    filesize = int(filesize_string)

    received = 0

    with open("downloaded_" + filename, "wb") as f:
        while received < filesize:
            chunk = client_socket.recv(4096)

            if not chunk:
                break

            f.write(chunk)
            received += len(chunk)

    client_socket.close()

    print(f"Downloaded {received} bytes to downloaded_{filename}")


if __name__ == "__main__":
    main()