# data-migration-agent

![Status](https://img.shields.io/badge/status-em%20progresso-yellow?style=for-the-badge&logo=hammer&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.x-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)

Agente que limpa, migra e importa dados: conversa com você para entender a base, limpa só o que você aprovar e gera o script SQL e os CSVs. Ele não grava em nenhum banco.

- **Origens (planejado para a v1):** CSV, Excel, PostgreSQL, MySQL, SQLite.
- **Destinos:** MySQL, PostgreSQL.

Por enquanto só o ambiente e `--version` estão implementados. O restante está nos tickets em [`docs/issues/`](docs/issues/).

## Como o agente funciona

Uma CLI determinística (`sql-migration-agente`) faz a extração, a limpeza, a validação, a contagem e a geração do SQL, sem modelo de linguagem. Um harness (Claude Code, pi, Antigravity...) a conduz por meio de uma única skill, `/migrar`.

- O modelo vê só schema, perfil das colunas e amostras mascaradas. No harness isso depende de instrução e permissões.
- As regras de limpeza só são aprovadas por `sql-migration-agente approve`, num terminal interativo.
- Cada pasta onde o agente roda guarda suas convenções e memória (`patterns/`) e suas migrações (`workspace/`).
- Datas, valores de preenchimento, códigos e separação de textos são convenções de cada projeto, não regras fixas.

## Exemplo do script (importação para MySQL)

Um arquivo `veiculos.csv` indo para a tabela `Veiculo`, num projeto cuja convenção usa `IdTmp`, código para combustível e `0` para colunas sem origem:

```sql
ALTER TABLE `Veiculo` ADD COLUMN `IdTmp` INT;
CREATE TABLE `tmp_veiculos` (`carro_id` TEXT, `marca` TEXT, `combustivel` TEXT);
LOAD DATA LOCAL INFILE 'veiculos.csv' INTO TABLE `tmp_veiculos`
  CHARACTER SET utf8mb4 FIELDS TERMINATED BY ';' OPTIONALLY ENCLOSED BY '"' IGNORE 1 LINES;
INSERT INTO `Veiculo` (`NomMarca`, `CodCombustivel`, `Inativo`, `IdTmp`)
SELECT `marca`,
  CASE `combustivel` WHEN 'Gasolina' THEN 1 WHEN 'Etanol' THEN 2 ELSE 0 END,
  0,
  CAST(`carro_id` AS SIGNED)
FROM `tmp_veiculos`;
DROP TABLE `tmp_veiculos`;
```

## Documentação

- [`CONTEXT.md`](CONTEXT.md): vocabulário do domínio.
- [`docs/decisions.md`](docs/decisions.md): log cronológico das decisões.
