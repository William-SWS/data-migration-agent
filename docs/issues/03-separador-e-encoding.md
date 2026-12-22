<!-- Issue #4: https://github.com/William-SWS/data-migration-agent/issues/4 -->

# 03: Separador e encoding detectados

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Arquivos com `,` ou `;`, em UTF-8, Latin-1 ou Windows-1252, são aceitos sem o usuário informar nada.

## Acceptance criteria

- [ ] Arquivos com `,` e com `;` produzem o mesmo CSV limpo
- [ ] Um arquivo em Windows-1252 sai correto em UTF-8
- [ ] Todas as colunas são lidas como texto (zeros à esquerda preservados)
- [ ] A leitura é preguiçosa (lazy), preparada para arquivos grandes
- [ ] O separador e o encoding detectados aparecem na saída

## Blocked by

- [02](02-ponta-a-ponta-minimo.md) (#3) — Primeira importação ponta a ponta (mínima)
