<!-- Issue #15: https://github.com/William-SWS/data-migration-agent/issues/15 -->

# 14: Criar as tabelas que faltam

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Para tabela de origem sem destino, o script propõe o `CREATE TABLE` com os tipos convertidos para o dialeto do destino. Para arquivos, os tipos vêm do perfil das colunas e são confirmados pelo usuário.

## Acceptance criteria

- [ ] `boolean` do PostgreSQL vira `TINYINT(1)` no MySQL
- [ ] Chave primária, NOT NULL e DEFAULT são preservados
- [ ] Colunas binárias são transportadas em hexadecimal e decodificadas no script
- [ ] Tipo sem equivalente gera aviso, nunca conversão silenciosa
- [ ] Tabela existente não recebe `CREATE TABLE`

## Blocked by

- [13](13-schema-de-destino.md) (#14) — Schema de destino
