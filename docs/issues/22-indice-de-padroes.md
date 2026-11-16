<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/23. A fonte oficial é o GitHub. -->

# 22: Índice de padrões local

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Um índice por semelhança sobre a memória de padrões e o histórico de precedentes. `migra index rebuild` lê os YAML e grava um arquivo SQLite local, ignorado pelo git, com um vetor por entrada; `migra index search "<texto>"` devolve as entradas mais próximas com a pontuação, por força bruta. Os embeddings ficam atrás de uma interface única (texto → vetor): primeiro um modelo falso e determinístico, usado nos testes, depois um modelo local pequeno e multilíngue em CPU (`fastembed`), sem chave e sem GPU. O identificador do modelo fica gravado no índice, e trocar de modelo exige reconstruí-lo.

## Acceptance criteria

- [ ] `index rebuild` reconstrói o índice só a partir dos arquivos de `patterns/`
- [ ] `index search` devolve as entradas mais próximas com pontuação
- [ ] O índice não contém valores de células, só o que está nos YAML de padrões e histórico
- [ ] Com o modelo falso, os testes são determinísticos e não baixam nada
- [ ] O modelo local roda em CPU, sem chave de API
- [ ] Buscar num índice gerado por outro modelo gera erro pedindo `rebuild`
- [ ] O arquivo do índice está no `.gitignore`

## Blocked by

- [21](21-precedentes-e-learn.md) (#22) — Precedentes e `migra learn`
