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

### Detectar aparelhos desconhecidos

> ⚠️ Use apenas na sua própria rede ou com autorização por escrito de quem a administra.

O `descobrir.py` lê a tabela ARP do computador e avisa sobre qualquer aparelho que não esteja na sua lista de conhecidos.

1. Crie a lista a partir do exemplo (o `conhecidos.txt` fica fora do Git, pelo `.gitignore`):

```bash
cp conhecidos.exemplo.txt conhecidos.txt
```

2. Troque os MACs de exemplo pelos dos seus aparelhos, no formato `MAC nome`, um por linha.

3. Rode:

```bash
python3 src/descobrir.py
```

| Código de saída | Significado                                |
| --------------- | ------------------------------------------ |
| 0               | Todos os aparelhos são conhecidos          |
| 1               | Há pelo menos um aparelho desconhecido     |
| 2               | O arquivo de conhecidos não foi encontrado |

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
- [x] Detecção de aparelhos desconhecidos na rede local (`descobrir.py`)

- O `descobrir.py` só vê os aparelhos que conversaram recentemente com o computador (a tabela ARP é um cache) e só na mesma rede local.
- Celulares com endereço Wi-Fi privado podem aparecer com outro MAC em outra rede.
- O `descobrir.py` detecta, mas não bloqueia: bloquear é papel do roteador ou do firewall.

## Decisões de arquitetura

As decisões importantes do projeto estão registradas em [`docs/adr/`](docs/adr/), uma por arquivo.
