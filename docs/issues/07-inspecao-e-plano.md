<!-- Issue #8: https://github.com/William-SWS/data-migration-agent/issues/8 -->

# 07: Inspeção, plano e aprovação

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`inspect` conta o que cada regra de limpeza mudaria e gera o plano com tudo `approved: false`. `sql-migration-agente approve` é o único jeito de aprovar e exige terminal interativo. `apply` executa só o aprovado. A primeira regra é célula vazia vira NULL.

## Acceptance criteria

- [ ] `inspect` não altera a origem e grava relatório e plano em `workspace/<migração>/`
- [ ] O relatório mostra a contagem por regra e as linhas totalmente vazias
- [ ] `approve` recusa rodar sem terminal interativo
- [ ] `apply` ignora um `approved: true` editado à mão
- [ ] Nenhuma linha é removida por esta regra
- [ ] Sem regra aprovada, os dados saem como entraram

## Blocked by

- [03](03-separador-e-encoding.md) (#4) — Separador e encoding detectados
