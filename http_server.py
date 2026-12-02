import socket

HOST = "127.0.0.1"
PORT = 8080

HTML_OK = (b"HTTP/1.1 200 OK\r\n"
           b"Content-Type: text/html; charset=utf-8\r\n"
           b"Content-Length: 70\r\n"
           b"\r\n"
           b"<html><head><title>Test</title></head><body><h1>Hello, HTTP!</h1></body></html>")

HTML_404 = (b"HTTP/1.1 404 Not Found\r\n"
            b"Content-Type: text/html; charset=utf-8\r\n"
            b"Content-Length: 58\r\n"
            b"\r\n"
            b"<html><head><title>404</title></head><body><h1>Not Found</h1></body></html>")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        print(f"Сервер работает: http://{HOST}:{PORT}/")
        while True:
            conn, addr = s.accept()
            with conn:
                request = conn.recv(1024).decode("utf-8", errors="replace")
                print(f"Запрос от {addr}:\n{request}\n")
                if request.startswith("GET / HTTP/1.1") or request.startswith("GET / HTTP/1.0"):
                    conn.sendall(HTML_OK)
                else:
                    conn.sendall(HTML_404)

if __name__ == "__main__":
    main()
