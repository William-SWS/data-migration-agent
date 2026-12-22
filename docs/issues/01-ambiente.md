<!-- Issue #2: https://github.com/William-SWS/data-migration-agent/issues/2 -->

# 01: Ambiente do projeto

**Status:** concluído

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

O projeto existe como pacote Python gerenciado pelo `uv`, com a CLI `sql-migration-agente` respondendo a `--version` e a suíte de testes verde. `workspace/` fica fora do git desde o início.

## Acceptance criteria

- [x] `uv sync` cria o ambiente com as dependências de desenvolvimento
- [x] `uv run sql-migration-agente --version` mostra a versão do projeto
- [x] `uv run pytest` passa com um teste que chama a CLI em processo
- [x] `workspace/` está no `.gitignore`

## Blocked by

- Nenhum
