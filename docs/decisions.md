# Log de decisões

Registro cronológico e append-only das decisões do projeto. Uma seção `## AAAA-MM-DD` por dia; cada decisão nova entra no fim da seção do dia. Para revisar uma decisão anterior, adicione uma entrada nova que referencie a antiga pelo número, sem reescrever a original.

Complementa (não substitui) os ADRs em `docs/adr/` e as issues do tracker do projeto (ver `AGENTS.md`).

## 2026-11-01

Decisões extraídas do brief inicial do usuário (antes da entrevista):

1. **Escopo de banco: só MySQL.** Outros SGBDs e migração de schema entre SGBDs ficam fora de escopo por enquanto (não prioritários).
2. **Objetivo do agente:** auxiliar na limpeza dos dados de origem (CSV, Excel) e sugerir as queries SQL de migração no padrão `ALTER TABLE <destino> ADD COLUMN IdTmp INT;` → `INSERT INTO <destino> (...) SELECT ... FROM <tabela_externa>;` → `DROP TABLE <tabela_externa>;`.
3. **Padrão de migração:** a tabela de destino sempre recebe a coluna temporária `IdTmp`, preenchida com o ID original da base externa; colunas do destino que não existem na origem entram como `0` (conforme os exemplos do brief; a regra exata de valores padrão ainda será confirmada na entrevista).
4. **CSV limpo usa `;` como separador.**
5. **Datas no CSV limpo no formato `aaaa-mm-dd`**, nunca com o ano abreviado.
6. **CPF e CNPJ sem pontos, barras ou traços** no CSV limpo, e sempre verificados.
7. **Antes de alterar dados, o agente informa quantos registros serão modificados ou deletados.**
8. **Regras de separação de strings:** o agente deve conseguir mover o título (Dr./Dra.) do nome de um médico para outra coluna, e permitir criar outras regras de separação de strings.
9. **Memória de padrões (desejável):** o agente deve guardar e reaproveitar padrões de migrações anteriores (ex.: título e sexo costumam virar códigos).

Decisões da rodada 1 da entrevista:

10. **Arquitetura: núcleo Python determinístico + skill do Claude Code.** O núcleo Python faz limpeza, validação, contagem e geração de SQL a partir de um arquivo de mapeamento, sem LLM. Uma skill do Claude Code, por cima, sugere mapeamentos de colunas e lembra padrões. Sem uso da API do Claude (sem chave e sem custo por uso).
11. *(Entrada retirada em 2026-12-22.)*
12. **Células vazias viram NULL no CSV limpo.** Essa é a única transformação de vazio. Nenhuma linha é removida automaticamente, nem as totalmente vazias; no máximo elas aparecem no relatório.
13. **Exemplos do brief valem como estão.** Os trechos que pareciam truncados são tratados como o padrão real do usuário; não bloqueiam o projeto.
14. **Escopo do IdTmp: só criar.** O script gerado segue `ALTER TABLE <destino> ADD COLUMN IdTmp INT;` → `INSERT ... SELECT ... FROM <externa>;` → `DROP TABLE <externa>;` e é entregue ao analista que o executa em produção. Remapear FKs via IdTmp e remover a coluna `IdTmp` (`DROP COLUMN`) ficam fora de escopo por enquanto.
15. **A importação do CSV limpo para o MySQL é feita pelo usuário no DBeaver.** O agente não gera `CREATE TABLE` nem `LOAD DATA` para a tabela externa.
16. **Acesso ao banco: no máximo somente leitura.** O agente também aceita a DDL do banco/tabela de destino (colada ou em arquivo) e entende o schema de destino a partir dela. Nunca executa ALTER, INSERT nem DROP: só gera o `.sql`.
17. **Excel na v1:** `.xlsx` lido direto, com escolha da aba. `.xls` fica para depois.
18. **Encoding e números:** o encoding de entrada é detectado e a saída é sempre UTF-8. Vírgula decimal é normalizada para ponto.
19. **CPF/CNPJ e outros formatos:** remover pontuação, completar zeros à esquerda (11/14 dígitos) e validar os dígitos verificadores. Inválidos vão para o relatório e são decididos caso a caso; nada é excluído automaticamente. A v1 também valida CEP, UF e telefone.
20. **Formato de data de saída fixo em `aaaa-mm-dd`, sem exceção** (reforça a entrada 5). Como interpretar datas de entrada ambíguas (dd/mm vs mm/dd, ano com 2 dígitos) ainda está em aberto.
21. **Fluxo de aprovação:** dry-run obrigatório com contagem e amostras por regra, aprovação regra a regra, e nenhuma deleção sem aprovação explícita (detalha a entrada 7).
22. **Colunas de destino ausentes na origem recebem `0` quando não são data** (esclarece a entrada 3). O valor padrão para colunas de data ainda está em aberto; o exemplo do brief usou `'2000-01-01'`.
23. **A tabela externa é sempre toda `VARCHAR(500)`.** Ao importar o CSV pelo DBeaver, o usuário define todas as colunas como `VARCHAR(500)`. Os `SELECT` gerados precisam considerar isso (conversões/casts para o tipo de destino).
24. **Separação de strings na v1: só a extração do título Dr./Dra.** (detalha a entrada 8). O agente precisa aprender regras novas conforme forem surgindo no uso, então a memória de padrões tem que ser extensível pelo uso.
25. **Contexto técnico:** MySQL 8.x. Arquivos de centenas a centenas de milhares de linhas, possivelmente milhões; o design deve suportar arquivos grandes (streaming/processamento em lotes).
26. **Spec e tickets publicados como arquivos locais em `docs/issues/`** (sem issue tracker).
27. **Idioma:** documentação em pt-BR, código em inglês, termos de domínio vindos do banco (`fatinstituicao`, `IdTmp`, `NomFantasia`...) mantidos em português.

## 2026-11-02

Decisões da rodada 2 da entrevista:

28. **Datas de entrada sempre no formato brasileiro (dd/mm).** Ano com 2 dígitos é resolvido por uma regra de corte configurável. Toda data inferida ou inválida aparece no dry-run (complementa a entrada 20).
29. **Colunas de data ausentes na origem recebem uma data de preenchimento**, por padrão `'2000-01-01'`, configurável por coluna (resolve a pendência da entrada 22). Motivo dado pelo usuário: `DtaCadastro` não existia na origem, então uma data arbitrária foi colocada no destino. Ambiguidade menor, que não bloqueia: no exemplo de `fatinstituicao`, `DtaInclusao` recebeu `0`, o que não foi explicado.
30. **NULL no CSV limpo é campo vazio.** O SQL gerado envolve cada coluna da origem em `NULLIF(TRIM(col), '')`, o que funciona com qualquer configuração de importação do DBeaver (detalha a entrada 12).
31. **CAST explícito no SELECT** para o tipo de destino (lido da DDL) sempre que ele não for texto, já que a tabela externa é toda `VARCHAR(500)` (entrada 23).
32. **Códigos aplicados via `CASE` no SQL**, como nos exemplos do brief. O CSV limpo guarda o valor textual limpo. `ELSE 0` é o padrão.
33. **Extração do título Dr./Dra.:** a limpeza cria a coluna `titulo` no CSV, remove o prefixo do nome e reconhece as variações sem diferenciar maiúsculas ("Dr", "DR.", "Dra", "Drª"...). Nome sem título deixa `titulo` vazio (→ NULL → `ELSE 0`).
34. **Tabelas de código não são semeadas agora.** Requisito: ao configurar/inicializar o agente, o usuário precisa conseguir declarar que uma coluna de uma tabela de destino recebe tratamento de tabela de código, e então definir os códigos dela.
35. **Memória de padrões em YAML versionado, em `patterns/`**: sinônimos de colunas por tabela de destino, tabelas de código, valores padrão por coluna e regras de separação de strings. É global (não por cliente) e só muda com confirmação do usuário; a skill propõe os acréscimos e a CLI valida os arquivos. O usuário aprovou com a condição de ser a melhor forma atual de um agente aprender padrões. Justificativa registrada: o que se aprende aqui são correspondências exatas e auditáveis (Dr.→1, `Nome Fantasia`→`NomFantasia`), em volume pequeno (centenas de entradas), e consumidas por código determinístico. Arquivos estruturados versionados dão precisão, diff legível, revisão humana e testes, sem infraestrutura. Embeddings/banco vetorial servem para recuperar por semelhança em grandes volumes de texto não estruturado: aqui trariam infraestrutura e resultados não determinísticos para um problema de busca exata. A memória do próprio Claude Code (texto livre em CLAUDE.md/memória automática) não é legível pela CLI nem validável. Não existe um padrão único "mais moderno" para isso; essa é a escolha adequada a esse volume e à exigência de auditoria. Busca semântica pode ser acrescentada depois, se o vocabulário crescer muito.
36. **Arquivo de mapeamento YAML por migração** como contrato entre a skill e o núcleo Python. Ele contém: arquivo de origem, aba, tabela externa, tabela de destino, coluna de origem do `IdTmp` e, para cada coluna de destino, a origem e a transformação (renomear, CAST, CASE de códigos, constante). A skill gera o rascunho; a CLI gera o `.sql` a partir dele de forma determinística. Aprovado com a mesma condição e justificativa da entrada 35.
37. **Sugestão de equivalência de colunas em camadas:** primeiro a CLI, de forma determinística (nome normalizado sem acento/caixa, sinônimos da memória, similaridade de texto); depois a skill (Claude), por semântica, para as que sobrarem; o usuário confirma cada uma. O rascunho marca a origem de cada sugestão (memória, similaridade, Claude). Aprovado com a mesma condição e justificativa da entrada 35: o determinístico primeiro deixa o resultado reproduzível e testável, e o LLM fica só onde é preciso entender significado.
38. **Privacidade (LGPD):** a skill só vê cabeçalhos, o perfil das colunas e amostras mascaradas geradas pela CLI, nunca o arquivo bruto.
39. **Dados de cada migração em `workspace/<nome-da-migração>/`**, pasta ignorada pelo git: entradas, CSV limpo, relatórios, plano, mapeamento e `.sql`.
40. **Dry-run em dois passos:** `inspect` gera o relatório (contagem e amostras mascaradas por regra) e um plano de limpeza em YAML com cada regra `approved: false`. O usuário (ou a skill, com confirmação dele) aprova regra a regra, e `apply` executa só as regras aprovadas e gera o CSV limpo (detalha a entrada 21).
41. **Inválidos (CPF/CNPJ/CEP/UF/telefone) decididos por regra, não por linha:** manter o valor original, virar NULL, ou excluir as linhas (só com aprovação explícita). Os inválidos também são exportados para um CSV separado, para revisão manual (detalha a entrada 19).
42. **Duplicatas:** detectar as exatas e as por documento (mesmo CPF/CNPJ). Para as exatas, oferecer remoção com aprovação; as por documento são só relatadas.
43. **Cabeçalhos originais do CSV são mantidos exatamente como vieram**, sem normalização (rejeita a proposta de snake_case). Motivo do usuário: o SQL só faz SELECT da tabela externa e INSERT no destino, então importa o conteúdo e não o nome na origem; manter os nomes originais também evita problemas no mapeamento. O SQL sempre usa crase.
44. **Nome padrão da tabela externa: o nome do arquivo** (`procedencias.csv` → `procedencias`), que o usuário pode sobrescrever. Esse ponto não foi discutido explicitamente; ficou o padrão proposto.
45. **Schema de destino na v1 vem só da DDL**, analisada com `sqlglot`. A conexão somente leitura via `information_schema` fica para um ticket posterior/opcional (detalha a entrada 16).
46. **Um único `.sql` por migração, cobrindo todas as tabelas de destino** (não um por tabela), com cabeçalho comentado para o analista (arquivo de origem, data, nº de linhas, regras aplicadas).
47. **Stack:** Python 3.12+ com `uv`; `polars` em modo streaming/lazy, com todas as colunas lidas como texto; `fastexcel`/`openpyxl` para `.xlsx`; `charset-normalizer` para encoding; `sqlglot` para DDL; `PyYAML`; `Typer` para a CLI; `pytest`.
48. **Uma única skill do Claude Code**, em `.claude/skills/migrar/`, invocada como `/migrar <arquivo>`. Ela conduz o fluxo todo (inspect → aprovação → apply → mapeamento → SQL → atualizar memória) chamando a CLI e entra nos últimos tickets, quando a CLI já funciona sozinha.

Decisões da rodada 3 da entrevista (o usuário aprovou todas as recomendações):

49. **Vocabulário do domínio adotado e registrado em `CONTEXT.md` na raiz:** migração, importação, arquivo de origem, CSV limpo, tabela externa, tabela de destino, ID de origem, equivalência, mapeamento, tabela de códigos, valor de preenchimento, regra de limpeza/separação, inspeção (relatório de inspeção, plano de limpeza), formato conhecido, inválido, memória de padrões, script de migração, analista.
50. **Cada arquivo de origem alimenta exatamente uma tabela de destino** na v1. Uma migração pode ter vários arquivos; a ordem dos blocos no script de migração é a ordem do mapeamento (detalha a entrada 46).
51. **`IdTmp` já existente:** se a DDL fornecida já mostrar `IdTmp` na tabela de destino, a CLI omite o `ALTER TABLE ... ADD COLUMN IdTmp` e escreve um aviso comentado no script. Caso contrário, mantém o padrão `ALTER` → `INSERT` → `DROP TABLE` (detalha a entrada 14).
52. **Cabeçalhos inválidos para o MySQL** (vazio, duplicado, mais de 64 caracteres) são sinalizados na inspeção, que propõe uma regra de renomear só aquela coluna, com aprovação. Todos os outros cabeçalhos ficam intactos (detalha a entrada 43).
53. **A inspeção relata valores longos demais:** mais de 500 caracteres (não cabem na tabela externa) e maiores que o tamanho da coluna de destino lido da DDL, com contagem e amostra mascarada.
54. **Valores sem código:** a inspeção conta os valores distintos que cairiam no `ELSE 0` de uma tabela de códigos e oferece incluí-los. Cada inclusão exige confirmação e vira memória de padrões.
55. **A chave primária auto-incremento fica fora do `INSERT`.** O valor de preenchimento é sempre explícito, mesmo quando a coluna tem `DEFAULT` na DDL (detalha as entradas 22 e 29).
56. **Tabelas de código configuradas por um comando reutilizável da CLI** (algo como `codes add <Tabela>.<Coluna>`), também exposto pela skill. Ele pergunta os pares valor → código e grava na memória de padrões, e serve tanto na configuração inicial quanto a qualquer momento depois (detalha a entrada 34).
57. **Granularidade: muitos tickets pequenos.** Cada ticket termina num resultado visível que o usuário roda.
58. **Primeira fatia, logo após a configuração do ambiente: tracer bullet ponta a ponta mínimo.** Ler um CSV com `,`, escrever com `;` e gerar um `INSERT ... SELECT` simples a partir de um mapeamento escrito à mão. Validações, Excel, memória e skill vêm como fatias seguintes.
59. **A conexão somente leitura ao banco é o último ticket, marcado como opcional** (detalha a entrada 45).
60. **Entrevista encerrada.** O usuário confirmou o entendimento compartilhado (fronteira vazia).
61. **Tracker: um board privado do GitHub Projects na conta `William-SWS`, substituindo a entrada 26.** Spec e tickets deixam de ser arquivos locais em `docs/issues/` e vão para esse board, que precisa ser privado. Formato provável, ainda pendente de confirmação do usuário: repositório privado `William-SWS/data-migration-agent` com as issues (spec incluída), ligado a um board Projects (v2) privado. Quem cria é o usuário, pela sessão principal.

Decisões da publicação da spec e dos tickets:

62. **Tracker definido (detalha a 61):** repositório privado `William-SWS/data-migration-agent`, criado pelo usuário. A spec é a issue #1 (etiqueta `spec`); os tickets são sub-issues da spec, com dependências "blocked by" nativas. O GitHub é a fonte oficial; `docs/issues/` guarda um espelho local.
63. **Tickets 7 e 8 da proposta fundidos** num só ("CPF, CNPJ, CEP, UF e telefone"), a pedido do usuário. São 19 tickets; o último (conexão somente leitura) é opcional.
64. **Costuras de teste:** a principal é a CLI (comandos sobre arquivos fictícios num diretório temporário, script comparado com arquivo esperado); a secundária é a interface dos formatos conhecidos (valor bruto → normalizado ou inválido), testada com tabelas de casos. A skill `/migrar` é verificada manualmente. Nenhum dado real entra no repositório.

## 2026-11-15

Rodada de revisão de escopo: o usuário quer um agente completo, não só uma skill. Esta rodada revisa as entradas 10, 35 e 48 e o *Out of Scope* da spec (sem reescrevê-los).

65. **Agente completo, com laço de agente próprio (revisa a 10 e a 48).** A CLI determinística continua sendo o núcleo e a única camada que toca nos dados. Sobre ela entra um laço de agente em Python (algo como `migrar chat`) que usa chave de API externa, além do modo em que um harness (Claude Code, OpenCode, pi) conduz a CLI. Dois modos de condução, uma única camada de ferramentas: o agente nunca ganha um caminho que a CLI não tenha. Fatos levantados em 2026-11-15 (fontes de terceiros, não a documentação oficial): os três harnesses leem skills no formato `SKILL.md`, e o MCP não é comum aos três (no pi tende a ser extensão), então o denominador comum é `SKILL.md` + CLI por shell.
66. **RAG como índice derivado; o YAML segue como fonte da verdade (revisa a 35).** O SQL gerado continua determinístico e revisável no diff, vindo do YAML. O RAG é reconstruível a partir do YAML e do histórico de migrações, e serve para sugerir equivalências por semelhança e explicar por que um padrão existe. Ele sugere, não decide. "Busca semântica/embeddings" sai de *Out of Scope*.
67. **O RAG guarda só estrutura e decisões, nunca valores de células.** Do conteúdo das migrações só entram nomes de colunas, tabelas de destino, regras aprovadas, equivalências, códigos e o motivo da decisão. Nenhum valor de célula é copiado. Assim o índice não tem dado pessoal.
68. **Privacidade em todos os modos, com garantia diferente (detalha a 38).** Mesma regra nos três: o modelo só vê cabeçalhos, perfil e amostras mascaradas. No laço próprio isso é garantido pelo código, porque as ferramentas nunca devolvem linhas brutas. No modo harness é política: instrução na skill mais `deny` de leitura em `workspace/` nas configs, já que o harness tem ferramentas de leitura próprias. A documentação deve dizer essa diferença.
69. **Escopo em duas fases.** Os 19 tickets iniciais são a Fase 1 (CLI + skill); o escopo novo (laço de agente, provedores, índice de padrões, empacotamento para harnesses) é a Fase 2, com tickets depois do #20. A skill do ticket 18 é a primeira superfície de harness; o ticket 19 segue opcional. Antes de publicar qualquer mudança no GitHub, as issues serão conferidas uma a uma e a alteração confirmada com o usuário.
70. **Pares de tabelas de códigos entram no índice, só depois de confirmados (detalha a 67).** Valores categóricos já confirmados na memória de padrões (ex.: `"Dr." → 1`) entram; valores livres (nomes, documentos, endereços) nunca. Os valores sem código que a inspeção encontra (decisão 54) não entram até serem confirmados.
71. **O índice guarda o resultado e as correções, com motivo (detalha a 66).** Cada precedente registra: o que foi sugerido, o que o usuário escolheu e o motivo, incluindo as rejeições. "Ajustes" significa as correções feitas no mapeamento e na limpeza durante a migração; ajustes posteriores no banco ficam fora, porque o agente nunca toca no banco.
72. **Provedores do modo próprio via LiteLLM.** Uma dependência única cobre Anthropic, OpenAI, OpenRouter, Gemini e modelos locais (Ollama). A chave vem de variável de ambiente com o nome padrão de cada provedor, nunca de arquivo do repositório. Se a dependência pesar, uma camada fina própria (Anthropic + OpenAI-compatível) é a alternativa.
73. **Embeddings plugáveis, com padrão local e gratuito.** O usuário pediu a melhor opção que rode em qualquer máquina e, havendo, uma gratuita e uma paga. Padrão: modelo local pequeno e multilíngue em CPU (via `fastembed`/ONNX), sem chave nem GPU. Opcional: embeddings por API do provedor (via LiteLLM), ativados pelo usuário. O índice é um arquivo SQLite local, ignorado pelo git, reconstruível a partir dos YAML, com busca por força bruta. O identificador do modelo de embedding fica gravado no índice; trocar de modelo exige reconstruí-lo, porque vetores de modelos diferentes não se comparam. (Escolha do assistente dentro da delegação do usuário; pode ser vetada.)
74. **Aprovação só por `migrar approve`, que exige terminal interativo.** O `apply` só aceita regras com aprovação gravada por esse comando; sem TTY ele recusa. No modo harness o modelo roda comandos sem TTY e é barrado, então o usuário aprova na sessão (por exemplo com `!`). No modo próprio a aprovação é uma pergunta do laço, fora da escolha do modelo (detalha a 21 e a 40).
75. **Uma única skill `SKILL.md`, fonte em `.claude/skills/migrar/`.** A documentação ensina a ligá-la no pi (por exemplo com link simbólico). Sem variante por harness até aparecer uma diferença real; um comando de instalação só se a instalação manual virar atrito (detalha a 65).
76. **Sessão do agente sem estado; o estado vive em `workspace/<migração>/`.** Um comando `migrar status` informa a etapa atual e o próximo passo. Qualquer modo retoma a partir dele, o que permite começar num modo ou harness e terminar em outro. O laço próprio não guarda nem retoma conversas.
77. **O histórico de precedentes é versionado em `patterns/history/<AAAA-MM-DD>-<rótulo>.yaml`.** Um comando `migrar learn` mostra os precedentes candidatos ao fim da migração e só grava após confirmação. O rótulo é livre e escolhido pelo usuário; a documentação avisa para não usar nome de cliente (detalha a 71). É a fonte que reconstrói o índice em qualquer máquina.
78. **O índice entra como camada de sugestão e como contexto do modelo (detalha a 37).** Ordem das camadas: memória de padrões → nome normalizado → similaridade → índice (marcado "índice", com pontuação) → Claude. Os precedentes mais próximos entram no contexto do modelo quando ele completa as sobras. Memória e similaridade continuam com precedência por serem exatas.
79. **Limites do laço próprio.** Limite de passos por turno (padrão 25) e teto de tokens por migração, ambos configuráveis; ferramentas devolvem saídas compactas, sem resumo automático de contexto; erro de ferramenta volta ao modelo como texto com o código da CLI, e após 2 falhas seguidas na mesma chamada o laço para e pergunta ao usuário; o gasto estimado de tokens aparece ao final de cada turno.
80. **O laço próprio é testado com provedor falso.** Respostas roteirizadas verificam o comportamento externo (ferramentas chamadas, aprovação pedida, limites respeitados), sem chamar modelo real. O índice é testado com um modelo de embedding falso e determinístico. A verificação manual com chave real fica documentada, como a da skill (detalha a 64).
81. **O nome da CLI é `migra` (corrige a grafia das entradas 74–77).** Onde aquelas entradas dizem `migrar approve`, `migrar status`, `migrar learn` e `migrar chat`, leia-se `migra approve`, `migra status`, `migra learn` e `migra chat`. `/migrar` continua sendo só o nome da skill.
82. **O `approve` entra no ticket 04 (issue #5), não num ticket novo.** O `inspect` gera o plano e `migra approve` é o único jeito de aprovar regras. Critério de aceite novo: `apply` ignora um `approved: true` editado à mão (detalha a 74).
83. **Fase 2: 8 tickets pequenos, numerados 20 a 27 (issues #21 a #28), sub-issues do #1, dependências "blocked by".** 20 `migra status` (bloqueado pelo 17); 21 precedentes e `migra learn` (17); 22 índice de padrões local com embedding falso e depois `fastembed`, `index rebuild`/`index search` (21); 23 camada "índice" no `suggest` (22); 24 opcional, embeddings por API via LiteLLM (22); 25 laço próprio `migra chat` com aprovação no laço, limites e provedor falso (20 e 18); 26 laço e skill usam os precedentes como contexto (23 e 25); 27 skill no OpenCode e no pi, com regras de `deny` e verificação manual, que confirma o diretório de skills do pi (18). O 25 depende da skill de propósito: o fluxo é validado uma vez na mão, num harness, antes de o laço próprio existir. O 24 é opcional como o 19.
84. **Issues a alterar no GitHub, conferidas em 2026-11-15:** o #1 (spec: *Solution*, *Out of Scope*, arquitetura, módulos, stories 66–69 e stories novas), o #5 (ticket 04: `approve`) e o #19 (ticket 18: skill neutra de harness, com `status`, o handoff do `approve` e as regras de `deny`). Os demais (#2–#4, #6–#18, #20) seguem válidos sem mudança. As alterações só vão ao GitHub depois de o usuário ver o diff e confirmar.
85. **Entrevista da revisão de escopo encerrada** (fronteira vazia), pendente da confirmação do usuário para passar à execução.
86. **Execução local confirmada pelo usuário; dois ajustes de detalhe (detalham a 83 e a 84).** (a) A chamada a `migra status` na skill entra no ticket 20, não no 18: o 18 vem antes e não pode depender de um ticket posterior; o 18 ganha só o handoff do `approve` e a regra de `deny` do Claude Code, e o 27 cobre o `deny` do OpenCode e do pi. (b) O ticket 25 (laço próprio) fica bloqueado pelo 18 e pelo 20, e o 26 pelo 23 e pelo 25. Espelhos locais atualizados. O GitHub segue sem alteração, à espera do OK do usuário sobre o diff.

## 2026-12-22

Revisão de escopo: o agente deixa de ser específico dos formatos e campos do fluxo original. Rodada 1 da entrevista:

87. **Saída: o script `.sql` e, quando houver limpeza, os CSVs limpos.** Se o agente também pode executar a carga no destino ainda está em aberto.
88. **Várias origens e destinos (revisa a 1).** v1: origens CSV, Excel, PostgreSQL, MySQL e SQLite; destinos MySQL e PostgreSQL. A arquitetura aceita novos adaptadores (SQL Server, Oracle); NoSQL fica fora.
89. **Convenções viram configuração por projeto (revisa as 6, 22, 24, 29 e 33).** `IdTmp`, extração de título, valores de preenchimento, CPF/CNPJ e datas dd/mm saem do núcleo fixo: o agente propõe na conversa e o usuário confirma. Os formatos ficam num catálogo opcional, e o fluxo original vira o exemplo pronto.
90. **Harnesses só por `SKILL.md` + CLI, sem MCP (revisa a 75).** Skill em `.agents/skills/`, com links para `.claude/skills/` e `.kiro/skills/`.
91. **O laço próprio (`chat`, LiteLLM) sai do escopo (revisa as 65, 72, 79 e 80).**
92. **O índice por embeddings fica adiado (revisa as 66, 73 e 78).** Ficam a memória em YAML e os precedentes, lidos direto pelo agente do harness.
93. **Privacidade mantida (68):** o modelo vê só schema, perfil e amostras mascaradas, também na conversa de contexto. No harness isso depende de instrução e permissões.
94. **O agente não grava em nenhum banco (fecha a 87; confirma a 16).** Entrega o `.sql` e os CSVs; quem executa é o usuário ou o analista.
95. **O próprio `.sql` carrega os dados (revisa a 15).** Cria a tabela externa e carrega o CSV (`LOAD DATA` no MySQL, `\copy` no PostgreSQL), um CSV por tabela, com ou sem limpeza. A importação pelo DBeaver continua como alternativa.
96. **Banco de origem lido por conexão direta, somente leitura (revisa as 45 e 59).** A credencial vem de variável de ambiente. Arquivos de backup `.sql` ficam fora: o usuário restaura num banco antes.
97. **Tabelas ausentes no destino:** o agente propõe o `CREATE TABLE` com os tipos convertidos, para revisão. Tabelas existentes recebem os dados.
98. **Uma migração de banco leva** tabelas, dados, chaves primárias, chaves estrangeiras, índices e restrições. Views, procedures, triggers e functions ficam fora.
99. **IDs (revisa a 14):** em destino vazio, os IDs originais são mantidos; em destino com dados, o `.sql` gera IDs novos e corrige as chaves estrangeiras, usando `IdTmp`. Fica nos últimos tickets.
100. **Cada tabela de origem vai para exatamente uma tabela de destino (confirma a 50).** Divisão e junção ficam fora da v1.
101. **Harnesses testados na v1:** Claude Code, pi e Antigravity. Codex e Kiro ficam documentados como não testados.
102. **Instalação única, dados por pasta (revisa a 35).** CLI e skill são instaladas no usuário; cada pasta em que o agente roda guarda suas convenções, memória de padrões e `workspace/`.
103. **Issues do GitHub reescritas no lugar.** As issues #1–#28 recebem o texto novo, sem apagar nenhuma; o usuário vê o texto antes da publicação.
104. **Escolhas de implementação do assistente, que o usuário pode vetar:**
    - **Banco:** SQLAlchemy para ler schema e dados e compilar o `CREATE TABLE`; `sqlglot` para ler DDL.
    - **Extração:** o banco de origem é extraído para Parquet em `workspace/`, o que preserva a diferença entre NULL e string vazia.
    - **NULL (revisa as 30 e 55):** NULL e string vazia continuam distintos no CSV limpo, na representação que o destino entende; o `.sql` não aplica `TRIM` nem troca vazio por NULL. Essa troca é regra de limpeza, com aprovação.
    - **Tabela externa (revisa as 23 e 44):** colunas `TEXT` e prefixo `tmp_`, para não truncar textos nem colidir com a tabela de destino.
    - **Ordem dos blocos (revisa a 50 na ordem):** segue as chaves estrangeiras; índices e chaves estrangeiras são criados depois da carga.
    - **Contexto da conversa:** o que o usuário explica sobre a base fica em `workspace/<migração>/context.md`, sem valores de células.

