"""Linha de comando do sql-migration-agente."""

from typing import Annotated

import typer

from sql_migration_agent import __version__

app = typer.Typer(
    name="sql-migration-agente",
    help="Limpa arquivos de origem e gera o script de migração para MySQL.",
    no_args_is_help=True,
)


def _show_version(value: bool) -> None:
    if value:
        typer.echo(f"sql-migration-agente {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-V",
            help="Mostra a versão do projeto e sai.",
            callback=_show_version,
            is_eager=True,
        ),
    ] = False,
) -> None:
    """Conduz a migração de um arquivo de origem para as tabelas do MySQL."""
