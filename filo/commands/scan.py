import typer
from pathlib import Path

from filo.filesystem.reader import get_files
from filo.rules.validator import filter_files_exist


def scan(
    folder: str = typer.Argument(
        ".",
        help="Directorio a escanear"
    ),
    recursive: bool = typer.Option(
        False,
        "--recursive",
        "-r",
        help="Incluir subdirectorios"
    )
):
    # ------------------- resolver path ---------------------
    path = Path(folder)

    if not path.is_absolute():
        path = Path.cwd() / path

    typer.echo(f"Escaneando: {path}")

    # ------------------ scan & valid -----------------------
    files = get_files(path, recursive)
    files = filter_files_exist(files)

    # ------------------ output -----------------------------
    if not files:
        typer.echo("No se encontraron archivos")
        raise typer.Exit()

    typer.echo(f"\nEncontrados {len(files)} archivos:\n")

    for file in files:
        typer.echo(f"  - {file}")