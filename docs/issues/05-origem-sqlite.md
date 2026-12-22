<!-- Issue #6: https://github.com/William-SWS/data-migration-agent/issues/6 -->

# 05: SQLite como origem

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`sql-migration-agente extract` lê um banco SQLite em modo somente leitura, via SQLAlchemy, e grava em `workspace/<migração>/` o modelo de schema (tabelas, colunas, tipos, chaves, índices, restrições) e os dados de cada tabela em Parquet. O restante do fluxo trata cada tabela como um arquivo de origem.

## Acceptance criteria

- [ ] O modelo de schema traz colunas, tipos, chaves primárias e estrangeiras, índices e restrições
- [ ] Cada tabela vira um arquivo Parquet, com NULL e string vazia distintos
- [ ] A conexão é somente leitura e o banco de origem não muda
- [ ] A extração processa em lotes

## Blocked by

- [02](02-ponta-a-ponta-minimo.md) (#3) — Primeira importação ponta a ponta (mínima)
