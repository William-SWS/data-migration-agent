<!-- Issue #25: https://github.com/William-SWS/data-migration-agent/issues/25 -->

# 24: Skill /migrar

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Uma `SKILL.md` em `.agents/skills/migrar/` conduz o fluxo conversando: pergunta o que cada tabela e coluna significa, salva as respostas em `context.md`, propõe convenções e equivalências, pede a aprovação e gera o script. Só lê schema, perfil e amostras mascaradas.

## Acceptance criteria

- [ ] `/migrar` sobre os fixtures chega a um script válido, com origem em arquivo e em banco
- [ ] O contexto é salvo sem valores de células e reaproveitado ao retomar
- [ ] A skill pede ao usuário que rode `approve` e espera
- [ ] A skill lê os precedentes antes de sugerir
- [ ] Sugestões do modelo são marcadas e confirmadas

## Blocked by

- [08](08-amostras-e-perfil.md) (#9) — Amostras mascaradas e perfil
- [18](18-tabelas-de-codigos.md) (#19) — Tabelas de códigos
- [22](22-status.md) (#23) — Estado da migração
- [23](23-precedentes-e-learn.md) (#24) — Precedentes e `learn`
- [20](20-chaves-indices-restricoes.md) (#21) — Chaves, índices e restrições
