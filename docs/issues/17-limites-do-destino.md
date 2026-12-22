<!-- Issue #18: https://github.com/William-SWS/data-migration-agent/issues/18 -->

# 17: Inspeção contra os limites do destino

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

A inspeção sinaliza nomes que o destino não aceita (vazio, duplicado, longo demais) e valores maiores que a coluna de destino.

## Acceptance criteria

- [ ] O limite de nome segue o dialeto (64 no MySQL, 63 no PostgreSQL)
- [ ] A renomeação só acontece com a regra aprovada
- [ ] Valores maiores que a coluna são contados, com amostra mascarada

## Blocked by

- [08](08-amostras-e-perfil.md) (#9) — Amostras mascaradas e perfil
- [13](13-schema-de-destino.md) (#14) — Schema de destino
