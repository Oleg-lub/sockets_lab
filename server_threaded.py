import socket
import threading

HOST = "127.0.0.1"
PORT = 12345

print_lock = threading.Lock()

def handle_client(conn, addr):
    """Обслуживает одного клиента в отдельном потоке."""
    with print_lock:
        print(f"[+] Подключён клиент {addr}")
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            with print_lock:
                print(f"[{addr}] сообщение: {data.decode(errors='replace')}")
            conn.sendall(data)
    except ConnectionResetError:
        pass
    finally:
        conn.close()
        with print_lock:
            print(f"[-] Клиент {addr} отключился")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Сервер слушает {HOST}:{PORT}. Ctrl+C — остановка.")
        try:
            while True:
                conn, addr = server.accept()
                t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
                t.start()
        except KeyboardInterrupt:
            print("\nСервер остановлен")

if __name__ == "__main__":
    main()
