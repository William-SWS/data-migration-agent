<!-- Issue #1: https://github.com/William-SWS/data-migration-agent/issues/1 -->

# Spec: agente de limpeza, migração e importação de dados

## Problem Statement

Dados chegam em arquivos (CSV, Excel) ou já estão num banco, e precisam ir para outro banco. O trabalho é manual e repetitivo:

- arquivos com separadores, encodings, datas e decimais sem uniformidade;
- tabelas e colunas da origem com nomes e significados diferentes das do destino;
- tipos que não têm o mesmo nome entre bancos;
- chaves estrangeiras que quebram quando os IDs mudam;
- nenhuma visão prévia do que a limpeza vai alterar ou remover;
- o que se aprendeu numa migração se perde;
- os dados podem ter informação pessoal e não podem ir inteiros para um modelo de linguagem.

## Solution

Uma CLI Python determinística, conduzida por um harness (Claude Code, pi, Antigravity e outros) através de uma única skill. O agente conversa com o usuário para entender a base, inspeciona, limpa só o que foi aprovado e entrega **um script `.sql` e os CSVs**. Ele não grava em nenhum banco.

- **Origens (planejado para a v1):** CSV, Excel (`.xlsx`), PostgreSQL, MySQL, SQLite.
- **Destinos:** MySQL, PostgreSQL.

Nada é fixo para um formato ou um conjunto de campos: datas, valores de preenchimento, `IdTmp`, separação de texto e tabelas de códigos são convenções de cada projeto, propostas na conversa e confirmadas pelo usuário.

## Fluxo

1. `extract` (só para banco de origem): schema e dados para `workspace/<migração>/`.
2. `inspect` e `profile`: relatório, plano de limpeza e perfil mascarado.
3. `approve`: o usuário aprova regra a regra, num terminal interativo.
4. `apply`: gera os dados limpos.
5. `schema`: lê o destino por DDL ou conexão somente leitura.
6. `suggest`: rascunha o mapeamento; o agente completa e o usuário confirma.
7. `sql`: gera o script e os CSVs.
8. `learn`: grava os precedentes confirmados.

## User Stories

1. Como usuário, quero apontar o agente para um arquivo ou um banco sem preparar nada antes.
2. Como usuário, quero conversar sobre o que cada tabela e coluna significa, e não repetir isso ao retomar.
3. Como usuário, quero saber quantos registros cada regra altera ou remove antes de aprovar.
4. Como usuário, quero que nada seja alterado ou removido sem a minha aprovação.
5. Como usuário, quero migrar um banco para outro com tabelas, dados, chaves, índices e restrições.
6. Como usuário, quero importar arquivos para tabelas existentes ou novas.
7. Como usuário, quero revisar o `CREATE TABLE` proposto e ser avisado de tipo sem equivalente.
8. Como usuário, quero que um destino com dados não tenha IDs sobrescritos.
9. Como usuário, quero receber um `.sql` legível e os CSVs, e rodar eu mesmo.
10. Como usuário, quero usar o agente em qualquer pasta, com convenções e memória separadas por projeto.
11. Como usuário, quero a mesma skill em harnesses diferentes.
12. Como usuário, quero que o modelo nunca veja dados pessoais sem máscara.

## Implementation Decisions

- **Sem LLM no núcleo.** O modelo é o do harness. A CLI é o único caminho até os dados.
- **Um modelo de schema** para origem e destino (tabelas, colunas, tipos, chaves, índices, restrições), preenchido por SQLAlchemy (conexão) ou `sqlglot` (DDL).
- **Extração** em Parquet, preservando NULL e string vazia. Processamento em lotes ou lazy.
- **Acesso a bancos somente leitura.** Credenciais em variáveis de ambiente.
- **Contratos em arquivo:** plano, mapeamento, perfil e `context.md` em `workspace/<migração>/`; convenções, códigos, sinônimos e precedentes em `patterns/`, na pasta onde o agente roda.
- **Aprovação** só por `approve`, com terminal interativo; `apply` ignora aprovações editadas à mão.
- **Script:** `CREATE TABLE` do que falta, tabela externa `tmp_*` em `TEXT`, carga do CSV (`LOAD DATA` ou `\copy`), `INSERT ... SELECT` com casts, ordem por chaves estrangeiras, índices e restrições depois da carga.
- **Privacidade:** o modelo vê só schema, perfil e amostras mascaradas. No harness isso depende de instrução e regras de `deny`, porque ele tem shell próprio.
- **Stack:** Python 3.12+, `uv`, `typer`, `polars`, `fastexcel`, `charset-normalizer`, `SQLAlchemy`, `sqlglot`, `PyYAML`, `pytest`.
- Código em inglês; documentação em pt-BR.

## Testing Decisions

- A costura principal é a CLI, sobre fixtures pequenos e fictícios, comparando o `.sql` com o esperado.
- Formatos conhecidos são testados por tabelas de casos.
- SQLite testa a extração sem servidor. PostgreSQL e MySQL têm verificação contra servidor local, e o script gerado é executado num banco de teste.
- A skill é verificada manualmente em cada harness.

## Out of Scope

- Gravar em qualquer banco.
- NoSQL, SQL Server e Oracle (a arquitetura aceita novos adaptadores).
- Views, procedures, triggers e functions.
- Ler arquivos de backup `.sql` como origem, e arquivos `.xls`.
- Dividir ou juntar tabelas (cada origem vai para um destino).
- Laço de agente próprio com chave de API, e índice por embeddings.
- Servidor MCP.

## Further Notes

Decisões em `docs/decisions.md`; vocabulário em `CONTEXT.md`.
