<!-- Issue #28: https://github.com/William-SWS/data-migration-agent/issues/28 -->

# 27: Destino com dados: remapear IDs

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Quando a tabela de destino já tem linhas, o script gera IDs novos, guarda o ID de origem em `IdTmp` e corrige as chaves estrangeiras por ele.

## Acceptance criteria

- [ ] IDs que colidem não sobrescrevem nem duplicam linhas
- [ ] As chaves estrangeiras apontam para os IDs novos
- [ ] Em destino vazio, os IDs originais são mantidos
- [ ] Se `IdTmp` já existe, o script não tenta criá-lo

## Blocked by

- [16](16-destino-postgresql.md) (#17) — Destino PostgreSQL
- [20](20-chaves-indices-restricoes.md) (#21) — Chaves, índices e restrições
