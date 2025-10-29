import socket
import time

def send_request(ip, port, path):
    """
    Abre conexão TCP com o servidor, envia uma requisição HTTP GET simples
    e mede o tempo total de ida e volta (RTT).
    Retorna (resposta_bytes, elapsed_segundos)
    """
    req = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {ip}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    start = time.time()
    s.connect((ip, port))
    s.sendall(req.encode("utf-8"))

    resposta_chunks = []
    while True:
        chunk = s.recv(4096)
        if not chunk:
            break
        resposta_chunks.append(chunk)

    end = time.time()
    s.close()

    elapsed = end - start
    resposta_total = b"".join(resposta_chunks)
    return resposta_total, elapsed
