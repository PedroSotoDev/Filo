import typer
from pathlib import Path
from filo.filesystem.reader import get_files
from filo.rules.validator import filter_file_extension
from filo.filesystem.mover import move_file
from filo.filesystem.deleter import delete_empty_folders

def classify_by_extension(
    folder: str = typer.Argument(
        ".",
        help="Directorio a organizar"
    ),
):
    
    folder = Path(folder)
    # ------------------- extraer y clasificar ---------------------
    files = get_files(folder, recursive=True)
    classified = filter_file_extension(files)

    for category, category_files in classified.items():

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        for file in category_files:
            move_file(file, destination_folder)
    
    # la eliminacion de carpetas vacias requiere testeo!!
    delete_empty_folders(folder)