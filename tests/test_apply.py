from pathlib import Path

from typer.testing import CliRunner

from sql_migration_agent.cli import app

runner = CliRunner()
SOURCE = Path(__file__).parent / "fixtures" / "veiculos.csv"


def test_apply_writes_semicolon_csv(tmp_path: Path) -> None:
    result = runner.invoke(app, ["apply", str(SOURCE), "--out", str(tmp_path)])

    assert result.exit_code == 0
    lines = (tmp_path / "veiculos.csv").read_text(encoding="utf-8").splitlines()
    assert lines[0] == "carro_id;marca;modelo;ano_fab;placa"
    assert lines[2] == "2;Volkswagen;Gol, 1.0;2015;DEF4G56"
    assert len(lines) == 4


def test_apply_refuses_to_everwrite_source(tmp_path: Path) -> None:
    copy = tmp_path / "veiculos.csv"
    copy.write_bytes(SOURCE.read_bytes())

    result = runner.invoke(app, ["apply", str(copy), "--out", str(tmp_path)])

    assert result.exit_code != 0
    assert copy.read_bytes() == SOURCE.read_bytes()
