#!/bin/bash
# monitor.sh - testa se cada host da lista responde ao ping

ARQUIVO="hosts.txt"

while read -r host; do
  if ping -c 1 -t 2 "$host" > /dev/null 2>&1; then
    echo "$host está ativo"
  else
    echo "$host está inativo"
  fi
done < "$ARQUIVO"
