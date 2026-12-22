<!-- Issue #13: https://github.com/William-SWS/data-migration-agent/issues/13 -->

# 12: Separação de texto e convenções do projeto

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Nasce a memória de padrões em YAML, na pasta onde o agente roda, com as convenções do projeto (ordem de data, valores de preenchimento, uso de `IdTmp`, regras de separação). A primeira regra de separação é a extração do título Dr./Dra., que vem como exemplo pronto e não como padrão.

## Acceptance criteria

- [ ] As regras de separação vêm dos YAML, não do código
- [ ] Com o exemplo ativado, `Dr. João Silva` vira `João Silva` e `titulo` `Dr.`
- [ ] Sem convenção declarada, nenhuma coluna é separada
- [ ] Um YAML inválido gera erro claro
- [ ] Duas pastas diferentes têm convenções independentes

## Blocked by

- [07](07-inspecao-e-plano.md) (#8) — Inspeção, plano e aprovação
