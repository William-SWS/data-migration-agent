<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/28. A fonte oficial é o GitHub. -->

# 27: A skill no OpenCode e no pi

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

A mesma `SKILL.md` de `.claude/skills/migrar/` passa a ser usada no OpenCode e no pi, sem variante por harness. A aula verifica, rodando cada harness, onde cada um procura skills (o OpenCode lê `.claude/skills/`; o diretório do pi ainda não foi confirmado) e documenta como ligar a skill (por exemplo, link simbólico), as regras de `deny` de leitura em `workspace/` de cada harness e a diferença de privacidade entre os modos (garantida pelo código no modo próprio; por instrução e permissões no modo harness).

## Acceptance criteria

- [ ] `/migrar` roda o fluxo sobre os fixtures no OpenCode, com a mesma `SKILL.md`
- [ ] O mesmo no pi, com o diretório de skills do pi confirmado e documentado
- [ ] A documentação traz as regras de `deny` de leitura em `workspace/` de cada harness
- [ ] A documentação diz com clareza que, no modo harness, a privacidade depende de instrução e permissões
- [ ] `migra approve` recusa rodar sem terminal interativo em cada harness, e a aula mostra como o usuário aprova na sessão
- [ ] Se aparecer uma diferença real entre os harnesses, ela é registrada em `docs/decisions.md`

## Blocked by

- [18](18-skill-migrar.md) (#19) — Skill /migrar
