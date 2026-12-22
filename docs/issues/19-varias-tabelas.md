<!-- Issue #20: https://github.com/William-SWS/data-migration-agent/issues/20 -->

# 19: Várias tabelas num script, na ordem certa

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Uma migração com várias tabelas gera um único `.sql`, com os blocos ordenados pelas chaves estrangeiras e um cabeçalho comentado.

## Acceptance criteria

- [ ] Tabelas referenciadas são carregadas antes das que as referenciam
- [ ] Ciclos são resolvidos criando as chaves estrangeiras depois da carga
- [ ] O cabeçalho traz origens, data, linhas e regras aplicadas
- [ ] Cada tabela de origem vai para uma tabela de destino

## Blocked by

- [15](15-script-tipado.md) (#16) — Script com tipos e preenchimento
