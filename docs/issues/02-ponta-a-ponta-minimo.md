<!-- Issue #3: https://github.com/William-SWS/data-migration-agent/issues/3 -->

# 02: Primeira importação ponta a ponta (mínima)

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Um CSV fictício vira um CSV limpo com `;` e um `.sql` para MySQL, a partir de um mapeamento YAML escrito à mão. O script cria a tabela externa `tmp_<tabela>`, carrega o CSV com `LOAD DATA`, faz o `INSERT ... SELECT` e remove a tabela externa.

## Acceptance criteria

- [ ] O CSV limpo mantém os cabeçalhos e as linhas, separado por `;` e em UTF-8
- [ ] O script cria a tabela externa, carrega o CSV, insere e remove a tabela externa, nessa ordem
- [ ] Nomes de tabelas e colunas aparecem entre crases
- [ ] Teste pela CLI compara o `.sql` com um arquivo esperado
- [ ] A verificação manual roda o script num MySQL local com `local_infile` ligado

## Blocked by

- [01](01-ambiente.md) (#2) — Ambiente do projeto
