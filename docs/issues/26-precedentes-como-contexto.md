<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/27. A fonte oficial é o GitHub. -->

# 26: Precedentes como contexto do agente

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Quando o agente completa as equivalências que sobraram, ele recebe os precedentes mais próximos do índice como contexto, em vez de adivinhar só pelos nomes: o laço próprio os inclui na chamada ao modelo e a skill passa a consultar `migra index search` antes de sugerir. Cada sugestão feita assim marca que veio do Claude com apoio de precedentes.

## Acceptance criteria

- [ ] No laço próprio, as colunas pendentes chegam ao modelo junto com os precedentes mais próximos
- [ ] A skill consulta `index search` para as colunas pendentes antes de sugerir
- [ ] Sem índice, o fluxo funciona como antes
- [ ] Os precedentes enviados ao modelo não contêm valores de células
- [ ] A sugestão marca a origem e o usuário a confirma

## Blocked by

- [23](23-indice-na-sugestao.md) (#24) — O índice na sugestão de equivalências
- [25](25-laco-proprio.md) (#26) — Laço de agente próprio
