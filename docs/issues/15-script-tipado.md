<!-- Issue #16: https://github.com/William-SWS/data-migration-agent/issues/16 -->

# 15: Script com tipos e preenchimento

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

O `INSERT ... SELECT` converte cada coluna para o tipo do destino. Colunas do destino sem equivalência recebem o valor de preenchimento declarado nas convenções. A chave auto-incremento sem origem fica fora do `INSERT`.

## Acceptance criteria

- [ ] Colunas de data, decimal e inteiro recebem o CAST correspondente
- [ ] O valor de preenchimento vem das convenções do projeto
- [ ] Coluna obrigatória sem origem e sem preenchimento impede gerar o script, com mensagem clara
- [ ] NULL e string vazia chegam distintos ao destino

## Blocked by

- [12](12-separacao-e-convencoes.md) (#13) — Separação de texto e convenções do projeto
- [14](14-criar-tabelas.md) (#15) — Criar as tabelas que faltam
