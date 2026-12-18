# monitor-rede

Ferramenta para monitorar equipamentos de uma rede local: verifica quais estão online, guarda o histórico e mostra tudo num painel web.

## Status

Em desenvolvimento (v0.1).

## Tecnologias

- Bash (versão original: `src/monitor.sh`)
- Python 3.9+ (`src/monitor.py`), só com a biblioteca padrão
- Git e GitHub

## Como usar

### Requisitos

- macOS (veja as limitações abaixo)
- Bash e `ping`, que já vêm instalados no sistema

### Passo a passo

1. Baixe o projeto:

   ```bash
   git clone https://github.com/Amprudente/monitor-rede.git
   cd monitor-rede
   ```

2. Crie a sua lista de endereços a partir do exemplo e edite com um endereço por linha:

   ```bash
   cp hosts.exemplo.txt hosts.txt
   ```

3. Rode o monitor:

   ```bash
   ./src/monitor.sh                  # usa o hosts.txt
   ./src/monitor.sh outra-lista.txt  # usa outra lista

   ### Versão em Python
   ```

Requer Python 3.9 ou mais recente. Não é preciso instalar dependências.

```bash
python3 src/monitor.py hosts.exemplo.txt
```

O resultado aparece na tela e é gravado em `status.json`, como na versão em Bash.

### Resultado

Na tela, uma linha por endereço:

```text
127.0.0.1 está ativo
192.0.2.1 está inativo
```

E o arquivo `status.json`, que outros programas podem ler:

```json
[
  { "host": "127.0.0.1", "status": "ativo" },
  { "host": "192.0.2.1", "status": "inativo" }
]
```

## Limitações

- **"Inativo" nem sempre significa desligado:** muitos servidores e firewalls bloqueiam o ping por segurança. Um equipamento pode estar funcionando e mesmo assim aparecer como inativo.
- **Funciona apenas no macOS:** o script usa `ping -t 2` (tempo limite de 2 segundos), opção do `ping` do Mac. No Linux, a opção equivalente é `-W 2`, e `-t` tem outro significado.

## Próximos passos

- Testar também se uma porta responde (por exemplo, a 443, do HTTPS), o que é mais confiável que o ping.
- Funcionar também no Linux.
- [x] Versão em Python, organizada em funções
- [ ] API em Flask com SQLite, para guardar o histórico das verificações
- [ ] Página em Vue 3 + TypeScript para visualizar o status
- [ ] Teste de portas (por exemplo, a 443)
