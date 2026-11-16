<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/25. A fonte oficial é o GitHub. -->

# 24: (Opcional) Embeddings por API

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Alternativa paga ao modelo local: o usuário pode ativar embeddings por API do seu provedor, via LiteLLM, para o índice de padrões. A chave vem de variável de ambiente com o nome padrão do provedor, nunca de arquivo do repositório. Só texto estrutural do índice é enviado (nunca valores de células).

## Acceptance criteria

- [ ] Um parâmetro de configuração escolhe o modelo de embedding (local ou API)
- [ ] Com a API ativa, `index rebuild` e `index search` usam o provedor escolhido
- [ ] A chave não é gravada em nenhum arquivo versionado
- [ ] O modelo usado fica gravado no índice, e trocar de modelo exige `rebuild`
- [ ] Os testes usam um provedor falso e não chamam API real

## Blocked by

- [22](22-indice-de-padroes.md) (#23) — Índice de padrões local
