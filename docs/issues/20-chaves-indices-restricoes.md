<!-- Issue #21: https://github.com/William-SWS/data-migration-agent/issues/21 -->

# 20: Chaves, índices e restrições

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Depois da carga, o script cria chaves estrangeiras, índices, únicos e checks das tabelas novas.

## Acceptance criteria

- [ ] Índices e restrições da origem aparecem no destino
- [ ] O que não tem equivalente no destino gera aviso no script
- [ ] Uma migração PostgreSQL para MySQL roda ponta a ponta com os fixtures

## Blocked by

- [19](19-varias-tabelas.md) (#20) — Várias tabelas num script, na ordem certa
