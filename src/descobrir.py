#!/usr/bin/env python3
"""descobrir.py - avisa sobre aparelhos da rede local que não estão na lista de conhecidos."""

import os
import subprocess
import sys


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


def ler_conhecidos(arquivo):
    """Devolve um dicionário {mac: nome} com os aparelhos conhecidos."""
    conhecidos = {}
    with open(arquivo) as f:
        for linha in f:
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue

            partes = linha.split(maxsplit=1)
            mac = normalizar_mac(partes[0])
            nome = partes[1] if len(partes) > 1 else "(sem nome)"
            conhecidos[mac] = nome
    return conhecidos


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "conhecidos.txt"

    if not os.path.isfile(arquivo):
        print(f"Erro: arquivo não encontrado: {arquivo}")
        print("Uso: python3 src/descobrir.py [arquivo-de-conhecidos]")
        sys.exit(2)

    conhecidos = ler_conhecidos(arquivo)
    desconhecidos = 0

    for aparelho in ler_tabela_arp():
        mac = aparelho["mac"]
        if mac in conhecidos:
            print(f"[OK]      {aparelho['ip']} {mac} {conhecidos[mac]}")
        else:
            print(f"[ALERTA]  {aparelho['ip']} {mac} DESCONHECIDO")
            desconhecidos += 1

    print()
    print(f"Resumo: {desconhecidos} aparelho(s) desconhecido(s)")
    sys.exit(1 if desconhecidos > 0 else 0)


if __name__ == "__main__":
    main()