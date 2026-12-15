#!/usr/bin/env python3
"""monitor.py - versão em Python do monitor.sh"""

import json
import os
import subprocess
import sys

arquivo = sys.argv[1] if len(sys.argv) > 1 else "hosts.txt"
saida = "status.json"

if not os.path.isfile(arquivo):
    print(f"Erro: arquivo não encontrado: {arquivo}")
    print("Uso: python3 src/monitor.py [arquivo-de-hosts]")
    sys.exit(1)

resultados = []
ativos = 0
inativos = 0

with open(arquivo) as f:
    for linha in f:
        host = linha.strip()
        if not host:
            continue

        resultado = subprocess.run(
            ["ping", "-c", "1", "-t", "2", host],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        if resultado.returncode == 0:
            status = "ativo"
            ativos += 1
        else:
            status = "inativo"
            inativos += 1

        print(f"{host} está {status}")
        resultados.append({"host": host, "status": status})

with open(saida, "w") as f:
    json.dump(resultados, f, indent=2)

print()
print(f"Resumo: {ativos} ativo(s), {inativos} inativo(s), total {ativos + inativos}")