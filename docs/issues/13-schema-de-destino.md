<!-- Issue #14: https://github.com/William-SWS/data-migration-agent/issues/14 -->

# 13: Schema de destino

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`schema` lê o destino por arquivo de DDL ou por conexão somente leitura, em MySQL ou PostgreSQL, no mesmo modelo usado na origem.

## Acceptance criteria

- [ ] DDL de MySQL e de PostgreSQL são lidas
- [ ] A conexão somente leitura produz o mesmo modelo
- [ ] DDL inválida gera erro claro

## Blocked by

- [06](06-origem-postgresql-mysql.md) (#7) — PostgreSQL e MySQL como origem
