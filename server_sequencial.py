import socket
from utils import build_http_response, parse_http_request, gerar_custom_id

HOST = "0.0.0.0"
PORT = 80

MATRICULA = "2025XXXX0168"  
NOME = "Leonardo Virgulino Rodrigues Carvalho"


def handle_client(conn, addr):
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
                "Servidor SEQUENCIAL respondeu GET\n"
                f"Path: {path}\n"
                f"Cliente: {addr[0]}\n"
                "Atendimento sequencial (1 conexão por vez)\n"
            )
        elif method == "POST":
            corpo = (
                "Servidor SEQUENCIAL recebeu POST\n"
                "Corpo enviado:\n"
                f"{body}\n"
                "Atendimento sequencial (1 conexão por vez)\n"
            )
        else:
            corpo = "Método não suportado neste servidor.\n"

        resposta = build_http_response(
            status_code=200,
            body=corpo,
            custom_id=gerar_custom_id(MATRICULA, NOME)
        )
        conn.sendall(resposta)

        print(f"[SEQUENCIAL] Resposta enviada para {addr[0]}")
    except Exception as e:
        print(f"[SEQUENCIAL] Erro processando {addr}: {e}")


def main():
    print("[SEQUENCIAL] Servidor iniciando...")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"[SEQUENCIAL] Servidor aguardando conexões na porta {PORT}...")
    except Exception as e:
        print(f"[SEQUENCIAL] Erro ao iniciar servidor: {e}")
        return

    while True:
        try:
            conn, addr = s.accept()
            print(f"[SEQUENCIAL] Conexão de {addr}")
            handle_client(conn, addr)
        except Exception as e:
            print(f"[SEQUENCIAL] Erro atendendo cliente: {e}")
        finally:
            try:
                conn.close()
            except:
                pass


if __name__ == "__main__":
    main()
