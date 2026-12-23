from pathlib import Path

from typer.testing import CliRunner

from sql_migration_agent.cli import app

runner = CliRunner()
TESTS = Path(__file__).parent


def test_sql_matches_expected_script(tmp_path: Path) -> None:  # compara com o gabarito
    out = str(tmp_path)
    runner.invoke(app, ["apply", str(TESTS / "fixtures" / "veiculos.csv"), "--out", out])

    result = runner.invoke(app, ["sql", str(TESTS / "fixtures" / "veiculos.yaml"), "--out", out])

    assert result.exit_code == 0
    script = (tmp_path / "migration.sql").read_text(encoding="utf-8")
    assert script == (TESTS / "expected" / "veiculos.sql").read_text(encoding="utf-8")
