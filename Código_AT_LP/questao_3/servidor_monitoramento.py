import json
import socket
import time
from datetime import datetime
import psutil

# === Função que converte bytes para gigabytes ===
def em_gb(valor):
    return round(valor / 1024 ** 3, 2)

# === Função que retorna as informações dos processadores ===
def informacoes_cpu():
    return {'nucleos_fisicos': psutil.cpu_count(logical=False), 'nucleos_logicos': psutil.cpu_count(), 'uso_percentual': psutil.cpu_percent(interval=0.5)}

# === Função que retorna o uso da memória RAM e da memória swap ===
def informacoes_memoria():
    ram = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {'ram': {'total_gb': em_gb(ram.total), 'disponivel_gb': em_gb(ram.available), 'uso_percentual': ram.percent}, 'swap': {'total_gb': em_gb(swap.total), 'livre_gb': em_gb(swap.free), 'uso_percentual': swap.percent}}

# === Função que retorna a capacidade e o uso das partições de disco ===
def informacoes_discos():
    discos = []
    for particao in psutil.disk_partitions():
        try:
            uso = psutil.disk_usage(particao.mountpoint)
            discos.append({'dispositivo': particao.device, 'montagem': particao.mountpoint, 'total_gb': em_gb(uso.total), 'livre_gb': em_gb(uso.free), 'uso_percentual': uso.percent})
        except (PermissionError, OSError):
            continue
    return discos

# === Função que retorna os processos em execução ===
def informacoes_processos():
    lista = []
    for processo in psutil.process_iter(['pid', 'name', 'status']):
        lista.append(processo.info)
    return lista

# === Função que retorna os cinco processos com maior uso de CPU ===
def processos_top_5():
    processos = []
    for processo in psutil.process_iter(['pid', 'name']):
        try:
            processo.cpu_percent(None)
            processos.append(processo)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    time.sleep(0.5)
    lista = []
    for processo in processos:
        try:
            lista.append({'pid': processo.pid, 'nome': processo.info['name'], 'cpu_percentual': processo.cpu_percent(None)})
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return sorted(lista, key=lambda item: item['cpu_percentual'], reverse=True)[:5]

# === Função que retorna as interfaces e os dados de tráfego da rede ===
def informacoes_rede():
    trafego = psutil.net_io_counters()
    interfaces = {}
    for nome, enderecos in psutil.net_if_addrs().items():
        interfaces[nome] = [endereco.address for endereco in enderecos if endereco.family == socket.AF_INET]
    return {'interfaces_ipv4': interfaces, 'bytes_enviados': trafego.bytes_sent, 'bytes_recebidos': trafego.bytes_recv}

# === Função que retorna a data de inicialização do sistema ===
def informacoes_sistema():
    return {'inicio': datetime.fromtimestamp(psutil.boot_time()).strftime('%d/%m/%Y %H:%M:%S')}

# === Função que recebe as opções do cliente e devolve os dados em JSON ===
def atender_cliente(conexao):
    funcoes = {'1': informacoes_cpu, '2': informacoes_memoria, '3': informacoes_discos, '4': informacoes_processos, '5': processos_top_5, '6': informacoes_rede, '7': informacoes_sistema}
    with conexao, conexao.makefile('r', encoding='utf-8') as entrada:
        for linha in entrada:
            try:
                opcao = str(json.loads(linha).get('opcao', ''))
                if opcao == '8':
                    break
                resposta = funcoes[opcao]() if opcao in funcoes else {'erro': 'Opção inválida'}
            except (ValueError, TypeError, OSError, psutil.Error) as erro:
                resposta = {'erro': str(erro)}
            conexao.sendall((json.dumps(resposta, ensure_ascii=False) + '\n').encode('utf-8'))

# === Função que inicia o servidor TCP e aguarda conexões ===
def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind(('127.0.0.1', 5000))
        servidor.listen()
        print('Servidor aguardando na porta 5000')
        while True:
            conexao, endereco = servidor.accept()
            print('Cliente conectado:', endereco)
            atender_cliente(conexao)

if __name__ == '__main__':
    iniciar_servidor()
