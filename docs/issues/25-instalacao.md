<!-- Issue #26: https://github.com/William-SWS/data-migration-agent/issues/26 -->

# 25: Instalar e usar em qualquer pasta

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

A CLI é instalada com `uv tool install` e a skill é ligada no diretório de skills do usuário. Cada pasta onde o agente roda guarda `patterns/` e `workspace/` próprios.

## Acceptance criteria

- [ ] A CLI roda numa pasta qualquer, fora do repositório
- [ ] Os links para `.claude/skills/` e `.kiro/skills/` estão documentados
- [ ] `workspace/` entra no `.gitignore` da pasta, se ela for um repositório git

## Blocked by

- [24](24-skill-migrar.md) (#25) — Skill /migrar
