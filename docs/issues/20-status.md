<!-- Espelho de https://github.com/William-SWS/data-migration-agent/issues/21. A fonte oficial é o GitHub. -->

# 20: Estado da migração (`migra status`)

**Status:** aula

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

`migra status <migração>` lê `workspace/<migração>/` e diz em que etapa a migração está (inspecionada, plano aprovado, CSV limpo gerado, aguardando importação, schema lido, mapeamento rascunhado, script gerado) e qual é o próximo passo. O estado vive só nos arquivos da pasta: nenhuma conversa é guardada. A skill passa a chamar `status` ao iniciar, para retomar uma migração em qualquer harness.

## Acceptance criteria

- [ ] Uma pasta vazia mostra "nova migração" e o primeiro passo
- [ ] Cada arquivo produzido (plano, CSV limpo, mapeamento, `.sql`) avança a etapa mostrada
- [ ] O próximo passo sugerido é o comando da CLI a rodar
- [ ] `status` não altera nada na pasta
- [ ] A skill `/migrar` chama `status` no início e retoma da etapa certa

## Blocked by

- [17](17-sugestao-de-equivalencias.md) (#18) — Sugestão de equivalências
