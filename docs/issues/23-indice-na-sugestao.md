<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/24. A fonte oficial é o GitHub. -->

# 23: O índice na sugestão de equivalências

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`suggest` ganha uma camada nova, entre a similaridade de nomes e a sugestão por LLM: as colunas que a memória, o nome normalizado e a similaridade não resolveram são consultadas no índice de padrões. A sugestão sai marcada como "índice", com a pontuação. A ordem das camadas fica: memória de padrões, nome normalizado, similaridade, índice, Claude. Se o índice não existe, a camada é pulada com um aviso.

## Acceptance criteria

- [ ] Uma coluna sem sugestão exata, mas com precedente parecido, é sugerida com origem "índice" e pontuação
- [ ] Memória e similaridade continuam com precedência sobre o índice
- [ ] Sem índice construído, `suggest` funciona como antes e avisa que a camada foi pulada
- [ ] O usuário continua confirmando cada equivalência

## Blocked by

- [17](17-sugestao-de-equivalencias.md) (#18) — Sugestão de equivalências
- [22](22-indice-de-padroes.md) (#23) — Índice de padrões local
