<!-- Issue #22: https://github.com/William-SWS/data-migration-agent/issues/22 -->

# 21: Sugestão de equivalências

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`suggest` rascunha o mapeamento de tabelas e colunas: memória do projeto, nome normalizado e similaridade. Cada sugestão traz a origem.

## Acceptance criteria

- [ ] Um sinônimo na memória tem prioridade sobre a similaridade
- [ ] Cada sugestão marca a origem
- [ ] O que ficou sem sugestão é marcado como pendente
- [ ] Confirmar grava o sinônimo na memória

## Blocked by

- [12](12-separacao-e-convencoes.md) (#13) — Separação de texto e convenções do projeto
- [13](13-schema-de-destino.md) (#14) — Schema de destino
