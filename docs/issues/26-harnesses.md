<!-- Issue #27: https://github.com/William-SWS/data-migration-agent/issues/27 -->

# 26: Claude Code, pi e Antigravity

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

A mesma skill é verificada nos três harnesses, com as regras de `deny` de leitura em `workspace/` de cada um. Codex e Kiro são documentados como não testados.

## Acceptance criteria

- [ ] O fluxo roda nos três com a mesma `SKILL.md`
- [ ] `approve` recusa rodar sem terminal em cada um
- [ ] A documentação diz que no harness a privacidade depende de instrução e permissões

## Blocked by

- [25](25-instalacao.md) (#26) — Instalar e usar em qualquer pasta
