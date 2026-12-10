import time
from multiprocessing import Pool
from scanner_comum import listar_hosts, verificar_host, mostrar_resultados

# === Função que verifica os hosts usando vários processos ===
def executar():
    inicio = time.perf_counter()
    with Pool(processes=10) as processos:
        resultados = processos.map(verificar_host, listar_hosts())
    mostrar_resultados(resultados, inicio)

if __name__ == '__main__':
    executar()
