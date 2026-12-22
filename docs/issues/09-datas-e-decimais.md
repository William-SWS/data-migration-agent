<!-- Issue #10: https://github.com/William-SWS/data-migration-agent/issues/10 -->

# 09: Datas e decimais

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

Datas saem como `aaaa-mm-dd` e decimais com vírgula viram ponto. A ordem de entrada (por exemplo dd/mm) e o corte de ano com 2 dígitos são convenções declaradas, não fixas no código.

## Acceptance criteria

- [ ] Com a convenção dd/mm, `01/02/2020` vira `2020-02-01`
- [ ] O corte de ano com 2 dígitos é configurável
- [ ] Sem convenção declarada, datas ambíguas são relatadas e não convertidas
- [ ] Datas impossíveis são contadas como inválidas
- [ ] `1.234,56` vira `1234.56`

## Blocked by

- [07](07-inspecao-e-plano.md) (#8) — Inspeção, plano e aprovação
