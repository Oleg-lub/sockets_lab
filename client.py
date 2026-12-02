import socket

HOST = "127.0.0.1"
PORT = 12345

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print("Подключено. Пустая строка — выход.")
        while True:
            msg = input("> ")
            if not msg:
                break
            client.sendall(msg.encode())
            data = client.recv(1024)
            print("Эхо:", data.decode(errors="replace"))

if __name__ == "__main__":
    main()
