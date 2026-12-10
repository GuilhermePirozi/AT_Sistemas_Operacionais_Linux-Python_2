import time
from concurrent.futures import ThreadPoolExecutor
from scanner_comum import listar_hosts, verificar_host, mostrar_resultados

# === Função que verifica os hosts usando várias threads ===
def executar():
    inicio = time.perf_counter()
    with ThreadPoolExecutor(max_workers=50) as executor:
        resultados = list(executor.map(verificar_host, listar_hosts()))
    mostrar_resultados(resultados, inicio)

if __name__ == '__main__':
    executar()
