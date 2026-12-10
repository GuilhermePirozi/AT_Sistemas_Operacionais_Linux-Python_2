# Trabalho de Redes com Python

Instruções para executar as questões no Ubuntu pelo WSL.

## Preparação

No PowerShell, inicie o Ubuntu:

```powershell
wsl -d Ubuntu
```

No Ubuntu, acesse a pasta do projeto. O caminho abaixo é o usado no teste; substitua `guilh` pelo seu usuário do Windows e ajuste as pastas conforme o local onde salvou o projeto:

```bash
cd "/mnt/c/Users/guilh/Downloads/AT_Redes_Lp/Código_AT_LP"
```

Verifique o Python:

```bash
python3 --version
```

Na primeira execução, instale os componentes e prepare as bibliotecas:

```bash
sudo apt update
sudo apt install python3-venv libpcap0.8
python3 -m venv ~/ambiente_redes
~/ambiente_redes/bin/python -m pip install scapy psutil
```

A senha do `sudo` é a do Ubuntu. Não aparecem caracteres enquanto ela é digitada. O ambiente virtual e as bibliotecas só precisam ser instalados uma vez.

Para abrir outro terminal, abra outro PowerShell, execute `wsl -d Ubuntu` e acesse a pasta do projeto novamente. Em cada questão, os comandos com `cd questao_...` partem da pasta principal do projeto. Se estiver dentro de uma pasta de questão, use `cd ..` para voltar à pasta principal.

## Questão 1 — Port scanner

1. Consulte o endereço IPv4 do Ubuntu:

```bash
ip -4 addr
```

2. Entre na pasta e abra a configuração:

```bash
cd questao_1
nano scanner_comum.py
```

Altere `REDE` para uma sub-rede que você tem autorização para verificar. No teste foi utilizada `172.18.73.56/29`, que incluía o endereço `172.18.73.58` do WSL. O endereço do WSL pode mudar; confira antes de executar. Salve com **Ctrl + O**, confirme com **Enter** e saia com **Ctrl + X**.

3. Execute as três versões, uma de cada vez:

```bash
python3 scanner_monothread.py
python3 scanner_multithread.py
python3 scanner_multiprocessos.py
```

Cada programa mostra os hosts identificados, as portas abertas e o tempo total. `[]` significa que nenhuma das portas verificadas foi identificada como aberta. Como o teste utiliza conexões TCP, um host que não responder às tentativas pode não aparecer. A porta 56 segue o enunciado; a porta usual do DNS é 53.

### Resultado obtido no teste

Com a porta 80 aberta no host `172.18.73.58`, os tempos observados foram:

| Versão | Tempo |
| --- | ---: |
| Monothread | 13,53 s |
| Multithread | 2,71 s |
| Multiprocessos | 2,87 s |

Os valores podem variar conforme a rede e o computador.

### Teste de porta aberta

Em outro terminal Ubuntu, substitua o IP pelo endereço atual do WSL e inicie um servidor temporário:

```bash
sudo python3 -m http.server 80 --bind 172.18.73.58
```

Se a porta 80 já estiver sendo usada por outro programa, o servidor pode apresentar erro ao iniciar. Deixe o servidor aberto e execute novamente os scanners no primeiro terminal. A porta 80 deve aparecer se a conexão for aceita. Ao terminar, volte ao servidor e pressione **Ctrl + C**.

## Questão 2 — HTTP, HTTPS e captura

Use três terminais Ubuntu. Em cada um, acesse a pasta `questao_2` a partir da pasta principal:

```bash
cd questao_2
```

**Terminal 1 — servidor:**

```bash
python3 servidor_http.py
```

Deixe o servidor aberto. Ele usa as portas 8080 (HTTP) e 8443 (HTTPS).

**Terminal 2 — captura:**

```bash
sudo ~/ambiente_redes/bin/python capturar_trafego.py
```

Aguarde a mensagem `Aguardando tráfego` e mantenha a captura aberta.

**Terminal 3 — cliente:**

```bash
python3 cliente_http.py
```

O cliente acessa HTTP e HTTPS. No terminal da captura, observe a requisição e a resposta HTTP em texto e os dados TLS em hexadecimal. A mensagem de aplicação no HTTPS é protegida; a negociação TLS também contém informações de protocolo que não são necessariamente criptografadas. Como a captura é feita na interface local, os pacotes podem aparecer repetidos. Salve os registros da execução. Para parar a captura, use **Ctrl + C**. Mantenha o servidor aberto se for executar a questão 4 em seguida.

## Questão 3 — Cliente e servidor TCP com psutil

Use dois terminais Ubuntu. Em cada um, acesse a pasta a partir da pasta principal:

```bash
cd questao_3
```

**Terminal 1 — servidor:**

```bash
~/ambiente_redes/bin/python servidor_monitoramento.py
```

Deixe-o aguardando conexões.

**Terminal 2 — cliente:**

```bash
~/ambiente_redes/bin/python cliente_monitoramento.py
```

Digite uma opção de 1 a 7 e pressione Enter para consultar as informações. A opção 7 mostra a data e a hora de inicialização do sistema. Digite **8** para encerrar o cliente. No terminal do servidor, pressione **Ctrl + C** para encerrá-lo.

## Questão 4 — Three-way handshake e MSS

**Terminal 1 — servidor HTTP:** a partir da pasta principal:

```bash
cd questao_2
python3 servidor_http.py
```

Se o servidor da questão 2 já estiver aberto, mantenha-o em execução.

**Terminal 2 — captura:** a partir da pasta principal:

```bash
cd questao_4
sudo ~/ambiente_redes/bin/python capturar_handshake.py
```

Aguarde a mensagem de que a captura está pronta.

**Terminal 3 — cliente:** a partir da pasta principal:

```bash
cd questao_2
python3 cliente_http.py
```

No terminal da captura, observe as etapas **SYN**, **SYN-ACK** e **ACK**, os números de sequência e confirmação e o MSS anunciado em cada SYN. No teste local foi anunciado MSS de 65.495 bytes; o valor pode mudar conforme a interface e a conexão. Guarde o registro e pressione **Ctrl + C** para encerrar a captura e o servidor.
