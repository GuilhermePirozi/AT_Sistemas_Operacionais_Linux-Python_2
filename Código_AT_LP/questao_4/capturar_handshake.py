from scapy.all import IP, TCP, conf, sniff

PORTA = 8080
conexoes = {}

# === Função que busca o MSS anunciado nas opções de um pacote TCP ===
def buscar_mss(tcp):
    for nome, valor in tcp.options:
        if nome == 'MSS':
            return valor
    return None

# === Função que identifica e exibe as três etapas da conexão TCP ===
def mostrar_handshake(pacote):
    if IP not in pacote or TCP not in pacote:
        return
    ip, tcp = pacote[IP], pacote[TCP]
    flags = int(tcp.flags)
    origem = (ip.src, tcp.sport)
    destino = (ip.dst, tcp.dport)
    if flags & 0x02 and not flags & 0x10 and tcp.dport == PORTA:
        chave = (origem, destino)
        if chave in conexoes:
            return
        conexoes[chave] = 'SYN'
        etapa = 'SYN'
    elif flags & 0x02 and flags & 0x10 and tcp.sport == PORTA:
        chave = (destino, origem)
        if conexoes.get(chave) != 'SYN':
            return
        conexoes[chave] = 'SYN-ACK'
        etapa = 'SYN-ACK'
    elif flags & 0x10 and not flags & 0x02 and tcp.dport == PORTA:
        chave = (origem, destino)
        if conexoes.get(chave) != 'SYN-ACK':
            return
        del conexoes[chave]
        etapa = 'ACK'
    else:
        return
    print(f'{etapa}: {ip.src}:{tcp.sport} -> {ip.dst}:{tcp.dport} | seq={tcp.seq} ack={tcp.ack} janela={tcp.window}')
    if etapa != 'ACK':
        print('MSS anunciado:', buscar_mss(tcp), 'bytes')

if __name__ == '__main__':
    print('Aguardando conexão TCP na porta 8080. Pressione Ctrl+C para encerrar.')
    sniff(iface=conf.loopback_name, filter=f'tcp port {PORTA}', prn=mostrar_handshake, store=False)
