import shutil, os
from pathlib import Path

def delete_empty_folders(path: Path, *, dry_run: bool = False) -> list[Path]:
    path = Path(path)
    # ------------------------ validacion -----------------------------------------
    if not path.exists():
        raise FileNotFoundError(f"La ruta {path} no existe")

    if not path.is_dir():
        raise NotADirectoryError(f"{path} no es una carpeta")

    deleted: list[Path] = []
    errors: list[tuple[Path, Exception]] = []

    # ------------------------ accion ---------------------------------------------
    # bottom-up traversal <--- 🔍
    
    for folder in sorted(path.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if not folder.is_dir():
            continue

        # ❌ nunca tocar la raíz
        if folder == path:
            continue

        try:
            # comprobar si está vacía
            if any(folder.iterdir()):
                continue

            if dry_run:
                deleted.append(folder)
                continue

            folder.rmdir()
            deleted.append(folder)

        except Exception as e:
            errors.append((folder, e))

    return deleted
    