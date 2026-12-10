import ssl
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PASTA = Path(__file__).parent

class RespostaHTTP(BaseHTTPRequestHandler):
    # === Função que responde às requisições enviadas pelo cliente ===
    def do_GET(self):
        mensagem = 'Mensagem de teste do servidor'.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(mensagem)

# === Função que inicia os servidores HTTP e HTTPS ===
def iniciar_servidores():
    http = HTTPServer(('127.0.0.1', 8080), RespostaHTTP)
    https = HTTPServer(('127.0.0.1', 8443), RespostaHTTP)
    contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    contexto.load_cert_chain(PASTA / 'certificado.pem', PASTA / 'chave.pem')
    https.socket = contexto.wrap_socket(https.socket, server_side=True)
    threading.Thread(target=http.serve_forever, daemon=True).start()
    print('HTTP na porta 8080 e HTTPS na porta 8443')
    try:
        https.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        http.shutdown()
        http.server_close()
        https.server_close()

if __name__ == '__main__':
    iniciar_servidores()
