# 2. Identificar os aparelhos conhecidos pelo MAC, e não pelo IP

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

O descobrir.py compara os aparelhos da tabela ARP com uma lista de aparelhos conhecidos. Na rede doméstica, o roteador distribui os IPs por DHCP, e o mesmo aparelho pode receber outro IP depois de reiniciar ou de ficar um tempo desconectado.

## Decisão

Usar o endereço MAC como identificador dos aparelhos no `conhecidos.txt`. Antes de comparar, todo MAC é normalizado: letras minúsculas e 2 dígitos em cada parte, porque o macOS omite o zero à esquerda.

## Consequências

- **Positivas:** o aparelho continua reconhecido mesmo quando o IP muda.
- **Negativas:** celulares com endereço Wi-Fi privado podem usar outro MAC em outra rede ou depois de redefinir o recurso, e aparecer como desconhecidos.
- **Reavaliar quando:** o projeto precisar reconhecer aparelhos com MAC privado que muda com frequência.
