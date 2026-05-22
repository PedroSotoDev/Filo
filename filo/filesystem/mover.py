from pathlib import Path
import shutil


def move_file(src: Path, dst: Path) -> Path:

    src = Path(src)
    dst = Path(dst)

    # ---------------- VALIDACIÓN ----------------
    if not src.exists():
        raise FileNotFoundError(f"No existe: {src}")

    if not src.is_file():
        raise ValueError(f"No es un archivo: {src}")
    
    if not dst.is_dir():
        raise ValueError(f"El destino eno es un carpeta: {dst}")

    # ---------------- CREAR DESTINO ----------------
    dst.mkdir(parents=True, exist_ok=True)

    # ---------------- NOMBRE BASE ----------------
    base_name = src.stem          # foto
    extension = src.suffix        # .jpg

    final_path = dst / src.name

    # ---------------- RESOLVER COLISIONES ----------------
    counter = 1
    while final_path.exists():
        new_name = f"{base_name}_{counter}{extension}"
        final_path = dst / new_name
        counter += 1

    # ---------------- MOVER ----------------
    shutil.move(str(src), str(final_path))

    return final_path