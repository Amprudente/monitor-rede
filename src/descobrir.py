#!/usr/bin/env python3
"""descobrir.py - lista os aparelhos da tabela ARP da rede local."""

import subprocess


def normalizar_mac(mac):
    """Devolve o MAC em minúsculas, com 2 dígitos em cada parte."""
    partes = mac.lower().split(":")
    return ":".join(parte.zfill(2) for parte in partes)


def eh_aparelho(mac):
    """Broadcast e multicast não são aparelhos."""
    return mac != "ff:ff:ff:ff:ff:ff" and not mac.startswith("01:00:5e")


def ler_tabela_arp():
    """Devolve a lista de aparelhos da tabela ARP, cada um com ip e mac."""
    resultado = subprocess.run(["arp", "-a", "-n"], capture_output=True, text=True)
    aparelhos = []
    for linha in resultado.stdout.splitlines():
        partes = linha.split()
        if len(partes) < 4 or partes[2] != "at":
            continue
        if partes[3] == "(incomplete)":
            continue

        ip = partes[1].strip("()")
        mac = normalizar_mac(partes[3])
        if eh_aparelho(mac):
            aparelhos.append({"ip": ip, "mac": mac})
    return aparelhos


def main():
    for aparelho in ler_tabela_arp():
        print(aparelho["ip"], aparelho["mac"])


if __name__ == "__main__":
    main()