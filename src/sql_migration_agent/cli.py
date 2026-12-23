"""Linha de comando do sql-migration-agente."""

from pathlib import Path
from typing import Annotated

import typer

from sql_migration_agent import __version__
from sql_migration_agent.cleaning import write_clean_csv
from sql_migration_agent.script import write_script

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


@app.command(help="Grava o CSV limpo de um arquivo de origem.")
def apply(  # recebe os caminhos do terminal e chama o núcleo
    source: Annotated[Path, typer.Argument(exists=True, dir_okay=False, help="CSV de origem.")],
    out: Annotated[Path, typer.Option(help="Pasta de saída.")] = Path("workspace/output"),
) -> None:
    try:
        target = write_clean_csv(source, out)
    except ValueError as error:
        raise typer.BadParameter(str(error)) from error
    typer.echo(f"CSV limpo: {target}")


@app.command(help="Gera o script de migração a partir de um mapeamento YAML")
def sql(
    mapping: Annotated[Path, typer.Argument(exists=True, dir_okay=False, help="Mapeamento YAML")],
    out: Annotated[Path, typer.Option(help="Pasta com o CSV limpo.")] = Path("workspace/output"),
) -> None:
    target = write_script(mapping, out)
    typer.echo(f"Script de migração: {target}")
