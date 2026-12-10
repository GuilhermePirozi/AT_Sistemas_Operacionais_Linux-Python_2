import time
from scanner_comum import listar_hosts, verificar_host, mostrar_resultados

# === Função que verifica um host de cada vez ===
def executar():
    inicio = time.perf_counter()
    resultados = []
    for ip in listar_hosts():
        resultados.append(verificar_host(ip))
    mostrar_resultados(resultados, inicio)

if __name__ == '__main__':
    executar()
