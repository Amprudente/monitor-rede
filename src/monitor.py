#!/usr/bin/env python3
"""monitor.py - versão em Python do monitor.sh"""

import os
import sys

arquivo = sys.argv[1] if len(sys.argv) > 1 else "hosts.txt"

if not os.path.isfile(arquivo):
    print(f"Erro: arquivo não encontrado: {arquivo}")
    print("Uso: python3 src/monitor.py [arquivo-de-hosts]")
    sys.exit(1)

with open(arquivo) as f:
    for linha in f:
        host = linha.strip()
        if host:
            print(host)