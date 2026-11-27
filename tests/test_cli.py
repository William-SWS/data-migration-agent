from typer.testing import CliRunner

from sql_migration_agent import __version__
from sql_migration_agent.cli import app

runner = CliRunner()


def test_version() -> None:
    result = runner.invoke(app, ["--version"])

    assert result.exit_code == 0
    assert result.stdout.strip() == f"sql-migration-agente {__version__}"
