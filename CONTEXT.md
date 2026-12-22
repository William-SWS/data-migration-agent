# Limpeza, migração e importação de dados

Vocabulário do agente que limpa dados de arquivos ou bancos e gera o script que os leva para um banco MySQL ou PostgreSQL.

## O fluxo

**Migração**:
Uma entrega completa: uma ou mais tabelas de origem levadas para tabelas de destino, resultando em um único script de migração.

**Importação**:
Uma migração cuja origem são arquivos.
_Evitar_: carga (como sinônimo)

**Carga**:
O passo do script que lê um CSV limpo para dentro da tabela externa.

**Extração**:
A leitura de um banco de origem, somente leitura, para a pasta da migração.

**Inspeção**:
A análise da origem sem alterá-la (dry-run). Produz o relatório de inspeção e o plano de limpeza.
_Evitar_: análise, validação

**Relatório de inspeção**:
O resultado da inspeção: para cada regra de limpeza, quantos registros ela modifica ou deleta, com amostras mascaradas.

**Plano de limpeza**:
A lista das regras de limpeza propostas, cada uma com seu estado de aprovação. Só as regras aprovadas são aplicadas.

**Script de migração**:
O arquivo `.sql` gerado para uma migração. Cria o que falta, carrega os CSVs e insere nas tabelas de destino.
_Evitar_: query, script de importação

**Analista**:
Quem executa o script de migração no banco de destino, quando não é o próprio usuário. O agente nunca o executa.

## Condução

**Agente**:
O conjunto que conduz uma migração conversando com o usuário: o modelo de linguagem do harness mais as ferramentas da CLI. Nunca grava em banco.

**Harness**:
O programa que fornece o laço de agente e a conexão com o modelo (Claude Code, pi, Antigravity...).

**Projeto de migração**:
A pasta onde o agente roda, com suas próprias convenções, memória de padrões e migrações.

**Contexto da base**:
O que o usuário explicou sobre o significado de tabelas e colunas, guardado por migração, sem valores de células.

## Dados

**Origem**:
De onde os dados vêm: arquivos (CSV, Excel) ou um banco (PostgreSQL, MySQL, SQLite).
_Evitar_: base bruta

**Destino**:
O banco que recebe os dados (MySQL ou PostgreSQL).

**Tabela de origem**:
Uma tabela extraída do banco de origem, ou um arquivo de origem (uma aba, no Excel).

**Tabela de destino**:
A tabela do destino que recebe os dados, existente ou criada pelo script.
_Evitar_: tabela do sistema, tabela final

**CSV limpo**:
Os dados de uma tabela de origem depois das regras aprovadas, na representação que o destino entende.
_Evitar_: CSV tratado, arquivo final

**Tabela externa**:
A tabela provisória `tmp_*`, toda em texto, que o script cria no destino para carregar o CSV e remove no fim.
_Evitar_: tabela temporária, tabela de origem

**Modelo de schema**:
A descrição de tabelas, colunas, tipos, chaves, índices e restrições, igual para origem e destino.

**IdTmp**:
Coluna temporária na tabela de destino que guarda o identificador que cada registro tinha na origem.

**ID de origem**:
A coluna da origem cujo valor identifica o registro e alimenta o `IdTmp`.

**Remapeamento de IDs**:
Gerar IDs novos num destino com dados e corrigir as chaves estrangeiras a partir do `IdTmp`.

## Mapeamento

**Equivalência**:
O par entre uma coluna da origem e uma coluna da tabela de destino.
_Evitar_: de-para, correspondência

**Mapeamento**:
O conjunto de equivalências e transformações de uma migração, do qual o script de migração é gerado.

**Tabela de códigos**:
A tradução de valores textuais da origem para os códigos numéricos de uma coluna de destino (ex.: título "Dr." → 1, "Dra." → 2). Valores sem código recebem o `ELSE` declarado nas convenções.
_Evitar_: de-para, dicionário

**Valor de preenchimento**:
O valor declarado nas convenções para uma coluna de destino que não existe na origem.
_Evitar_: valor padrão, default

## Limpeza

**Regra de limpeza**:
Uma transformação ou validação aplicada aos dados da origem (data, documento, título...).
_Evitar_: tratamento, filtro

**Regra de separação**:
Uma regra de limpeza que divide um texto em mais de uma coluna, como tirar o título "Dr."/"Dra." do nome de um médico.

**Formato conhecido**:
Um tipo de valor com forma e validação definidas (CPF, CNPJ, CEP, UF, telefone, data), aplicado a uma coluna só quando aprovado.

**Inválido**:
Um valor que falha na validação do seu formato conhecido (ex.: CPF com dígito verificador errado). Sobre ele se decide por regra; nunca é descartado em silêncio.

**Célula vazia**:
Um campo sem valor na origem. Vira NULL só com a regra aprovada.
_Evitar_: registro vazio

**Amostra mascarada**:
Um trecho de valores reais em que os dados pessoais estão ocultados, que é a única forma em que os dados chegam ao modelo de linguagem.

## Aprendizado

**Memória de padrões**:
Tudo o que o agente aprendeu no projeto de migração e reaproveita: sinônimos de colunas, tabelas de código, convenções e regras de separação. Só muda com confirmação do usuário.
_Evitar_: histórico, cache

**Convenção**:
Uma escolha do projeto que o núcleo não fixa: ordem de data, valores de preenchimento, uso de `IdTmp`, regras de separação.

**Precedente**:
Um caso registrado de decisão do usuário: o que foi sugerido, o que ele escolheu e o motivo, incluindo as rejeições.
_Evitar_: exemplo, histórico

**Sinônimo de coluna**:
Um nome de coluna de origem já visto que corresponde a uma coluna de destino conhecida (ex.: `Nome Fantasia` → `NomFantasia`).
