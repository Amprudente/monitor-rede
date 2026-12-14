#!/usr/bin/env python3
"""monitor.py - versão em Python do monitor.sh"""

import sys

arquivo = sys.argv[1] if len(sys.argv) > 1 else "hosts.txt"

with open(arquivo) as f:
    for linha in f:
        host = linha.strip()
        if host:
            print(host)