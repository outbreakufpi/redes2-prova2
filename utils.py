import hashlib
import datetime

def gerar_custom_id(matricula: str, nome: str) -> str:
    """
    Gera um identificador baseado na matrícula e nome.
    Isso vai em cabeçalho HTTP pra identificar o aluno.
    """
    base = f"{matricula} {nome}".encode("utf-8")
    return hashlib.sha1(base).hexdigest()

def build_http_response(status_code=200, body="OK", custom_id=""):
    """
    Monta uma resposta HTTP manualmente.
    Retorna bytes prontos pra enviar via socket.
    """
    reason = {
        200: "OK",
        400: "Bad Request",
        404: "Not Found",
        500: "Internal Server Error"
    }.get(status_code, "OK")

    body_bytes = body.encode("utf-8")

    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        "Server: Redes2Server/1.0",
        "Content-Type: text/plain; charset=utf-8",
        f"Content-Length: {len(body_bytes)}",
        f"Date: {datetime.datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')}",
        f"X-Custom-ID: {custom_id}",
        "Connection: close",
        "",
        ""
    ]

    resposta = "\r\n".join(headers).encode("utf-8") + body_bytes
    return resposta

def parse_http_request(raw_data: bytes):
    """
    Lê a requisição recebida no socket e tenta extrair:
    method, path, headers, body.
    Se der erro, devolve (None, None, {}, "") pra não derrubar o servidor.
    """
    try:
        texto = raw_data.decode("utf-8", errors="replace")

        partes = texto.split("\r\n\r\n", 1)
        header_part = partes[0]
        body_part = partes[1] if len(partes) > 1 else ""

        linhas = header_part.split("\r\n")
        if len(linhas) == 0:
            return None, None, {}, ""

        primeira = linhas[0].split(" ")
        if len(primeira) < 2:
            return None, None, {}, ""

        method = primeira[0]
        path = primeira[1] if len(primeira) > 1 else "/"

        headers = {}
        for linha in linhas[1:]:
            if ":" in linha:
                k, v = linha.split(":", 1)
                headers[k.strip()] = v.strip()

        return method, path, headers, body_part
    except Exception:
        return None, None, {}, ""
