import statistics
import time
from client_http import send_request

SERVER_SEQ_IP = "10.16.8.10"
SERVER_CONC_IP = "10.16.8.11"

PORT = 80
N = 10  # número de requisições de teste por servidor


def run_tests(host, port, n=10):
    tempos_ms = []
    for _ in range(n):
        _, elapsed = send_request(host, port, "/teste")
        tempos_ms.append(elapsed * 1000.0)  # segundos -> ms
    return tempos_ms


if __name__ == "__main__":
    print("Aguardando servidores iniciarem...")
    time.sleep(5)

    print("== Teste no servidor SEQUENCIAL (GET) ==")
    lat_seq = run_tests(SERVER_SEQ_IP, PORT, n=N)
    print(f"Média: {statistics.mean(lat_seq):.3f} ms | Desvio: {statistics.pstdev(lat_seq):.3f} ms")
    print(f"Amostras (ms): {lat_seq}")

    print("\n== Teste no servidor CONCORRENTE (GET) ==")
    lat_conc = run_tests(SERVER_CONC_IP, PORT, n=N)
    print(f"Média: {statistics.mean(lat_conc):.3f} ms | Desvio: {statistics.pstdev(lat_conc):.3f} ms")
    print(f"Amostras (ms): {lat_conc}")
