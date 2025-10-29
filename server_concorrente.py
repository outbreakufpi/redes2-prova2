import socket
import threading
from utils import build_http_response, parse_http_request, gerar_custom_id

HOST = "0.0.0.0"
PORT = 80

MATRICULA = "2025XXXX0168"
NOME = "Leonardo Virgulino Rodrigues Carvalho"


def atender_thread(conn, addr):
    try:
        raw = conn.recv(4096)

        method, path, headers, body = parse_http_request(raw)

        if method is None:
            resposta = build_http_response(
                status_code=400,
                body="Bad Request",
                custom_id=gerar_custom_id(MATRICULA, NOME)
            )
            conn.sendall(resposta)
            return

        if method == "GET":
            corpo = (
                "Servidor CONCORRENTE respondeu GET\n"
                f"Path: {path}\n"
                f"Cliente: {addr[0]}\n"
                "Atendimento concorrente (threads)\n"
            )
        elif method == "POST":
            corpo = (
                "Servidor CONCORRENTE recebeu POST\n"
                "Corpo enviado:\n"
                f"{body}\n"
                "Atendimento concorrente (threads)\n"
            )
        else:
            corpo = "Método não suportado neste servidor.\n"

        resposta = build_http_response(
            status_code=200,
            body=corpo,
            custom_id=gerar_custom_id(MATRICULA, NOME)
        )
        conn.sendall(resposta)

        print(f"[CONCORRENTE] Resposta enviada para {addr[0]}")
    except Exception as e:
        print(f"[CONCORRENTE] Erro processando {addr}: {e}")
    finally:
        conn.close()


def main():
    print("[CONCORRENTE] Servidor iniciando...")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        s.bind((HOST, PORT))
        s.listen(50)
        print(f"[CONCORRENTE] Servidor aguardando conexões na porta {PORT}...")
    except Exception as e:
        print(f"[CONCORRENTE] Erro ao iniciar servidor: {e}")
        return

    while True:
        try:
            conn, addr = s.accept()
            print(f"[CONCORRENTE] Nova conexão de {addr}")
            t = threading.Thread(target=atender_thread, args=(conn, addr))
            t.start()
        except Exception as e:
            print(f"[CONCORRENTE] Erro aceitando conexão: {e}")


if __name__ == "__main__":
    main()
