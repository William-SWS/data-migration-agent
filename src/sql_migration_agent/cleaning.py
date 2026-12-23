from pathlib import Path

import polars as pl


def write_clean_csv(source: Path, out_dir: Path) -> Path:  # lê a origem e grava o CSV limpo
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{source.stem}.csv"
    if target.resolve() == source.resolve():
        raise ValueError("a saída sobrescreveria o arquivo de origem; escolha outra pasta")
    pl.scan_csv(source, infer_schema=False).sink_csv(target, separator=";")
    return target
