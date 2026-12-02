import socket
import threading
import time
import statistics

HOST = "127.0.0.1"
PORT = 12345
MESSAGES = 10   # сообщений на каждого клиента
MSG = "тестовое сообщение"

results = []          # время ответа, мс
results_lock = threading.Lock()

def client_worker():
    """Один клиент: MESSAGES сообщений, замер времени «отправил — получил эхо»."""
    rtt = []
    with socket.create_connection((HOST, PORT)) as c:
        for _ in range(MESSAGES):
            t0 = time.perf_counter()
            c.sendall(MSG.encode())
            data = c.recv(1024)
            rtt.append((time.perf_counter() - t0) * 1000)
            assert data.decode() == MSG, "эхо-ответ отличается от отправленного"
    with results_lock:
        results.extend(rtt)

def run(n_clients: int, repeats: int = 5):
    """N одновременных клиентов, медианное значение по повторам."""
    global results
    medians = []
    for _ in range(repeats):
        results = []
        threads = [threading.Thread(target=client_worker) for _ in range(n_clients)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        medians.append(statistics.median(results))
    return statistics.median(medians)

if __name__ == "__main__":
    print(f"{'клиентов':>9} {'медиана RTT, мс':>17}")
    for n in (1, 5, 10, 20):
        med = run(n)
        print(f"{n:>9} {med:>17.3f}")
