<!-- Issue #11: https://github.com/William-SWS/data-migration-agent/issues/11 -->

# 10: Catálogo de formatos conhecidos

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

CPF, CNPJ, CEP, UF e telefone formam um catálogo opcional. O formato de cada coluna é proposto no plano e só vale se aprovado. Inválidos têm ação por regra (manter, NULL ou excluir) e são exportados para revisão.

## Acceptance criteria

- [ ] Nenhum formato é aplicado a uma coluna sem aprovação
- [ ] CPF e CNPJ ficam só com dígitos, com zeros completados e verificadores validados
- [ ] Excluir linhas só acontece se aprovado
- [ ] Inválidos são exportados para um CSV separado
- [ ] Tabelas de casos cobrem válidos e inválidos de cada formato

## Blocked by

- [07](07-inspecao-e-plano.md) (#8) — Inspeção, plano e aprovação
