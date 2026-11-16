<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/22. A fonte oficial é o GitHub. -->

# 21: Precedentes e `migra learn`

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Ao fim de uma migração, `migra learn <migração>` reúne os precedentes candidatos: cada equivalência, código ou regra em que o usuário confirmou, corrigiu ou rejeitou uma sugestão (o que foi sugerido, o que ele escolheu e o motivo). O usuário confirma um a um, e só então eles são gravados em `patterns/history/<AAAA-MM-DD>-<rótulo>.yaml`, versionado no git. Os precedentes guardam só estrutura e decisões: nomes de colunas e tabelas, regras, equivalências e os pares já confirmados de tabelas de códigos, nunca valores de células.

## Acceptance criteria

- [ ] `learn` lista os precedentes candidatos, incluindo correções e rejeições, com o motivo
- [ ] Nada é gravado sem confirmação de cada precedente
- [ ] O arquivo gravado não contém nenhum valor de célula do fixture, exceto pares de tabelas de códigos confirmados
- [ ] O rótulo é escolhido pelo usuário e a documentação avisa para não usar nome de cliente
- [ ] Um arquivo de histórico inválido gera erro claro na CLI

## Blocked by

- [17](17-sugestao-de-equivalencias.md) (#18) — Sugestão de equivalências
