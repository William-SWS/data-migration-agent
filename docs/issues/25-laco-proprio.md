<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/26. A fonte oficial é o GitHub. -->

# 25: Laço de agente próprio (`migra chat`)

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`migra chat <migração>` conduz a migração com o modelo de linguagem do provedor do usuário, sem harness. O laço usa o LiteLLM e expõe ao modelo as ferramentas que a CLI já tem (`status`, `inspect`, `profile`, `suggest`, `index search`, `sql`...); nenhuma delas devolve linhas brutas. A aprovação de regras é uma pergunta do laço ao usuário, fora da escolha do modelo. O laço tem um limite de passos por turno (padrão 25) e um teto de tokens por migração, ambos configuráveis; erros de ferramenta voltam ao modelo como texto, e após 2 falhas seguidas na mesma chamada o laço para e pergunta ao usuário; o gasto estimado de tokens aparece ao final de cada turno. O estado vem de `workspace/` via `status`: o laço não guarda conversas.

## Acceptance criteria

- [ ] Com um provedor falso roteirizado, o laço chama as ferramentas na ordem esperada e chega a um script de migração
- [ ] O modelo não tem ferramenta que aprove regras: a aprovação só acontece por pergunta ao usuário
- [ ] O limite de passos e o teto de tokens interrompem o laço
- [ ] Duas falhas seguidas na mesma chamada fazem o laço parar e perguntar
- [ ] Nenhuma ferramenta devolve linhas brutas do arquivo de origem
- [ ] A chave vem de variável de ambiente, nunca de arquivo versionado
- [ ] Retomar uma migração começada na skill (ou o contrário) funciona a partir do `status`
- [ ] Verificação manual com chave real documentada na aula

## Blocked by

- [18](18-skill-migrar.md) (#19) — Skill /migrar
- [20](20-status.md) (#21) — Estado da migração
