import ssl
import urllib.request
from pathlib import Path

# === Função que envia uma requisição HTTP ou HTTPS e mostra a resposta ===
def fazer_requisicao(endereco, contexto=None):
    with urllib.request.urlopen(endereco, context=contexto) as resposta:
        print(f'{endereco}: {resposta.read().decode("utf-8")}')

if __name__ == '__main__':
    certificado = Path(__file__).parent / 'certificado.pem'
    contexto = ssl.create_default_context(cafile=str(certificado))
    fazer_requisicao('http://127.0.0.1:8080/teste')
    fazer_requisicao('https://127.0.0.1:8443/teste', contexto)
