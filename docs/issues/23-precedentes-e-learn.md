<!-- Issue #24: https://github.com/William-SWS/data-migration-agent/issues/24 -->

# 23: Precedentes e `learn`

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`learn` mostra o que o usuário confirmou, corrigiu ou rejeitou, com o motivo, e grava em `patterns/history/` só após confirmação.

## Acceptance criteria

- [ ] Nada é gravado sem confirmação de cada precedente
- [ ] Nenhum valor de célula é gravado, exceto pares de códigos confirmados
- [ ] Um histórico inválido gera erro claro

## Blocked by

- [21](21-sugestao-de-equivalencias.md) (#22) — Sugestão de equivalências
