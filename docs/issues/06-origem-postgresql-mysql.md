<!-- Issue #7: https://github.com/William-SWS/data-migration-agent/issues/7 -->

# 06: PostgreSQL e MySQL como origem

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

O `extract` passa a aceitar PostgreSQL e MySQL. A credencial vem de variável de ambiente, e o mesmo modelo de schema é produzido.

## Acceptance criteria

- [ ] PostgreSQL e MySQL produzem o mesmo modelo de schema do SQLite
- [ ] A transação é somente leitura
- [ ] A credencial vem de variável de ambiente e não é gravada em nenhum arquivo
- [ ] Views, procedures, triggers e functions são listadas como não migradas

## Blocked by

- [05](05-origem-sqlite.md) (#6) — SQLite como origem
