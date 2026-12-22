<!-- Issue #9: https://github.com/William-SWS/data-migration-agent/issues/9 -->

# 08: Amostras mascaradas e perfil

## Parent

[Spec](0000-spec-agente-migracao.md) (#1)

## What to build

O relatório ganha amostras de antes e depois, mascaradas. `profile` descreve cada coluna (contagens, vazios, formatos detectados, amostras mascaradas): é a única visão dos dados que o modelo tem, venha a origem de arquivo ou de banco.

## Acceptance criteria

- [ ] Cada regra traz amostras de antes e depois
- [ ] Nenhum CPF, CNPJ, nome, e-mail ou telefone aparece completo
- [ ] `profile` funciona para arquivo e para tabela extraída
- [ ] Teste garante que um valor sensível do fixture não aparece em nenhuma saída

## Blocked by

- [07](07-inspecao-e-plano.md) (#8) — Inspeção, plano e aprovação
