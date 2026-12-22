<!-- Issue #17: https://github.com/William-SWS/data-migration-agent/issues/17 -->

# 16: Destino PostgreSQL

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

O gerador ganha o dialeto PostgreSQL: `\copy`, aspas duplas, casts e ajuste das sequences depois de inserir IDs explícitos. O CSV segue a representação do destino.

## Acceptance criteria

- [ ] O script roda com `psql` num PostgreSQL local
- [ ] As sequences continuam do maior ID inserido
- [ ] Script comparado com arquivo esperado para cada dialeto

## Blocked by

- [15](15-script-tipado.md) (#16) — Script com tipos e preenchimento
