import errno
import ipaddress
import socket
import time

REDE = '172.18.73.56/29'
PORTAS = [20, 21, 22, 23, 25, 56, 80, 110, 443]
TEMPO_ESPERA = 0.3

# === Função que verifica as portas de um endereço da rede ===
def verificar_host(ip):
    ativo = False
    abertas = []
    for porta in PORTAS:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as conexao:
            conexao.settimeout(TEMPO_ESPERA)
            resultado = conexao.connect_ex((ip, porta))
            if resultado == 0:
                ativo = True
                abertas.append(porta)
            elif resultado in (errno.ECONNREFUSED, 10061):
                ativo = True
    return ip, ativo, abertas

# === Função que lista os endereços da sub-rede escolhida ===
def listar_hosts():
    return [str(ip) for ip in ipaddress.ip_network(REDE, strict=False).hosts()]

# === Função que exibe os hosts encontrados, suas portas abertas e o tempo total ===
def mostrar_resultados(resultados, inicio):
    for ip, ativo, portas in resultados:
        if ativo:
            print(f'Host ativo: {ip} | Portas abertas: {portas}')
    print(f'Tempo total: {time.perf_counter() - inicio:.2f} segundos')
