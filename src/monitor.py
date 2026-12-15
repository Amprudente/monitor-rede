#!/usr/bin/env python3
"""monitor.py - verifica se os hosts de uma lista respondem ao ping."""

import json
import os
import subprocess
import sys


def ler_hosts(arquivo):
    """Devolve a lista de hosts do arquivo, sem as linhas vazias."""
    hosts = []
    with open(arquivo) as f:
        for linha in f:
            host = linha.strip()
            if host:
                hosts.append(host)
    return hosts


def verificar_host(host):
    """Devolve "ativo" se o host responder ao ping; senão, "inativo"."""
    resultado = subprocess.run(
        ["ping", "-c", "1", "-t", "2", host],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if resultado.returncode == 0:
        return "ativo"
    return "inativo"


def salvar_json(resultados, saida):
    """Grava a lista de resultados em um arquivo JSON."""
    with open(saida, "w") as f:
        json.dump(resultados, f, indent=2)
        f.write("\n")


def main():
    arquivo = sys.argv[1] if len(sys.argv) > 1 else "hosts.txt"

    if not os.path.isfile(arquivo):
        print(f"Erro: arquivo não encontrado: {arquivo}")
        print("Uso: python3 src/monitor.py [arquivo-de-hosts]")
        sys.exit(1)

    resultados = []
    ativos = 0
    inativos = 0

    for host in ler_hosts(arquivo):
        status = verificar_host(host)
        if status == "ativo":
            ativos += 1
        else:
            inativos += 1
        print(f"{host} está {status}")
        resultados.append({"host": host, "status": status})

    salvar_json(resultados, "status.json")

    print()
    print(f"Resumo: {ativos} ativo(s), {inativos} inativo(s), total {ativos + inativos}")


if __name__ == "__main__":
    main()
    