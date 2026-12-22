<!-- Issue #12: https://github.com/William-SWS/data-migration-agent/issues/12 -->

# 11: Duplicatas

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

A inspeção detecta linhas idênticas, removíveis com aprovação, e linhas com a mesma chave ou documento, só relatadas.

## Acceptance criteria

- [ ] Duplicatas idênticas são contadas, com amostra mascarada
- [ ] A remoção só acontece com a regra aprovada
- [ ] Duplicatas por chave ou documento nunca são removidas

## Blocked by

- [10](10-formatos-conhecidos.md) (#11) — Catálogo de formatos conhecidos
