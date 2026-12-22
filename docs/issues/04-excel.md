<!-- Issue #5: https://github.com/William-SWS/data-migration-agent/issues/5 -->

# 04: Arquivos Excel (.xlsx)

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

A origem pode ser um `.xlsx`, com escolha da aba. O restante do fluxo é igual ao do CSV.

## Acceptance criteria

- [ ] Um `.xlsx` produz o mesmo CSV limpo que o CSV equivalente
- [ ] É possível escolher a aba; sem escolha, usa a primeira e diz qual foi
- [ ] Abas disponíveis são listadas quando a escolhida não existe

## Blocked by

- [03](03-separador-e-encoding.md) (#4) — Separador e encoding detectados
