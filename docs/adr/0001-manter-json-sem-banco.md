# 1. Manter o resultado em JSON, sem banco de dados, até a API em Flask

- **Status:** Aceita
- **Data:** 2026-12-20

## Contexto

O monitor-rede roda manualmente e grava o resultado em `status.json`, que é sobrescrito a cada execução. São poucos hosts, um único programa lê e grava o arquivo, e ninguém precisa consultar execuções anteriores.

Um banco de dados resolveria problemas que o projeto ainda não tem: histórico entre execuções, consultas, acesso simultâneo e grande volume de dados.

## Decisão

Manter o `status.json` como único armazenamento. O banco de dados (SQLite, via SQLAlchemy) será adotado junto com a API em Flask, quando a verificação passar a rodar de forma periódica.

## Consequências

- **Positivas:** nenhuma dependência nova; código simples; nenhuma nova superfície de ataque (SQL injection, permissões do arquivo do banco).
- **Negativas:** não há histórico. Não é possível saber quando um host caiu nem quantas vezes.
- **Reavaliar quando:** a verificação passar a rodar automaticamente ou surgir a necessidade de consultar o histórico.
