import json
import socket

# === Função que apresenta o menu de informações ao usuário ===
def mostrar_menu():
    print('\n1 - CPUs\n2 - Memória RAM e virtual\n3 - Discos\n4 - Processos\n5 - Processos Top 5 CPU\n6 - Redes\n7 - Inicialização do sistema\n8 - Sair')

# === Função que envia as opções ao servidor e mostra as respostas ===
def iniciar_cliente():
    with socket.create_connection(('127.0.0.1', 5000)) as conexao:
        with conexao.makefile('r', encoding='utf-8') as entrada:
            while True:
                mostrar_menu()
                opcao = input('Escolha uma opção: ').strip()
                conexao.sendall((json.dumps({'opcao': opcao}) + '\n').encode('utf-8'))
                if opcao == '8':
                    break
                resposta = entrada.readline()
                if not resposta:
                    print('Conexão encerrada pelo servidor.')
                    break
                print(json.dumps(json.loads(resposta), indent=2, ensure_ascii=False))

if __name__ == '__main__':
    iniciar_cliente()
