<!-- Issue #23: https://github.com/William-SWS/data-migration-agent/issues/23 -->

# 22: Estado da migração

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`sql-migration-agente status` lê `workspace/<migração>/` e diz a etapa atual e o próximo comando. Nenhuma conversa é guardada.

## Acceptance criteria

- [ ] Uma pasta vazia mostra o primeiro passo
- [ ] Cada arquivo produzido avança a etapa
- [ ] `status` não altera nada

## Blocked by

- [21](21-sugestao-de-equivalencias.md) (#22) — Sugestão de equivalências
