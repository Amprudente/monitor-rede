#!/bin/bash
# monitor.sh - testa cada host da lista e grava o resultado em status.json

ARQUIVO="${1:-hosts.txt}"
SAIDA="status.json"
primeiro="sim"

if [ ! -f "$ARQUIVO" ]; then
  echo "Erro: arquivo não encontrado: $ARQUIVO"
  echo "Uso: ./src/monitor.sh [arquivo-de-hosts]"
  exit 1
fi

echo "[" > "$SAIDA"

while read -r host || [ -n "$host" ]; do
  if ping -c 1 -t 2 "$host" > /dev/null 2>&1; then
    status="ativo"
  else
    status="inativo"
  fi

  echo "$host está $status"

  if [ "$primeiro" = "sim" ]; then
    primeiro="nao"
  else
    echo "," >> "$SAIDA"
  fi

  echo -n "  {\"host\": \"$host\", \"status\": \"$status\"}" >> "$SAIDA"
done < "$ARQUIVO"

echo "" >> "$SAIDA"
echo "]" >> "$SAIDA"

