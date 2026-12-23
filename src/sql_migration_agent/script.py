from pathlib import Path

import polars as pl
import yaml


def quote(name: str) -> str:  # coloca crases em volta de um nome de tabela ou coluna
    return "`" + name.replace("`", "``") + "`"


def literal(text: str) -> str:  # põe aspas em volta de um texto
    return "'" + text.replace("\\", "\\\\").replace("'", "''") + "'"


def write_script(mapping_file: Path, out_dir: Path) -> Path:  # gera o sql a partir do mapeamento
    mapping = yaml.safe_load(mapping_file.read_text(encoding="utf-8"))
    source = mapping["source_table"]
    columns = mapping["columns"]
    csv_file = out_dir / f"{source}.csv"
    headers = pl.scan_csv(csv_file, separator=";", infer_schema=False).collect_schema().names()
    staging = quote(f"tmp_{source}")
    destination = quote(mapping["destination_table"])
    staging_columns = ", ".join(f"{quote(header)} TEXT" for header in headers)
    into = ", ".join(quote(name) for name in columns)
    select = ", ".join(quote(name) for name in columns.values())

    script = f"""CREATE TABLE {staging} ({staging_columns});
LOAD DATA LOCAL INFILE {literal(csv_file.name)} INTO TABLE {staging}
  CHARACTER SET utf8mb4
  FIELDS TERMINATED BY ';' OPTIONALLY ENCLOSED BY '"' ESCAPED BY ''
  LINES TERMINATED BY '\\n'
  IGNORE 1 LINES;
INSERT INTO {destination} ({into})
SELECT {select} FROM {staging};
DROP TABLE {staging};
"""
    target = out_dir / "migration.sql"
    target.write_text(script, encoding="utf-8")
    return target
