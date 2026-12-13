# monitor-rede

Ferramenta para monitorar equipamentos de uma rede local: verifica quais estão online, guarda o histórico e mostra tudo num painel web.

## Status

Em desenvolvimento (v0.1).

## Tecnologias

- Bash (versão atual)
- Próximas versões: Python, Flask, Vue 3 com TypeScript e Docker

## Limitações

- **"Inativo" nem sempre significa desligado:** muitos servidores e firewalls bloqueiam o ping por segurança. Um equipamento pode estar funcionando e mesmo assim aparecer como inativo.
- **Funciona apenas no macOS:** o script usa `ping -t 2` (tempo limite de 2 segundos), opção do `ping` do Mac. No Linux, a opção equivalente é `-W 2`, e `-t` tem outro significado.

## Próximos passos

- Testar também se uma porta responde (por exemplo, a 443, do HTTPS), o que é mais confiável que o ping.
- Funcionar também no Linux.
