from scapy.all import IP, TCP, Raw, conf, sniff

# === Função que mostra os dados capturados nas conexões HTTP e HTTPS ===
def mostrar_pacote(pacote):
    if IP not in pacote or TCP not in pacote or Raw not in pacote:
        return
    tcp = pacote[TCP]
    dados = bytes(pacote[Raw].load)
    if 8080 in (tcp.sport, tcp.dport):
        print('\nHTTP:', dados.decode('utf-8', errors='replace'))
    elif 8443 in (tcp.sport, tcp.dport):
        print('\nHTTPS/TLS em hexadecimal:', dados[:100].hex(' '))

if __name__ == '__main__':
    print('Aguardando tráfego. Pressione Ctrl+C para encerrar.')
    sniff(iface=conf.loopback_name, filter='tcp and (port 8080 or port 8443)', prn=mostrar_pacote, store=False)
