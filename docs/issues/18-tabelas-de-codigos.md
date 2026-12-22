<!-- Issue #19: https://github.com/William-SWS/data-migration-agent/issues/19 -->

# 18: Tabelas de códigos

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`codes add <Tabela>.<Coluna>` declara a tradução de valores para códigos, aplicada por `CASE ... ELSE` no script. A inspeção lista os valores sem código e oferece incluí-los.

## Acceptance criteria

- [ ] Os pares são gravados na memória do projeto, só com confirmação
- [ ] O script gera o `CASE` com o `ELSE` declarado nas convenções
- [ ] Valores sem código são listados com contagem

## Blocked by

- [12](12-separacao-e-convencoes.md) (#13) — Separação de texto e convenções do projeto
- [15](15-script-tipado.md) (#16) — Script com tipos e preenchimento
