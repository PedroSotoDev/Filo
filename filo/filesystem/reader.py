import os
from pathlib import Path

def get_files(folder: str = ".", recursive: bool = False) -> list[Path]:
    path = Path(folder)

    if recursive:
        return [p for p in path.rglob("*") if p.is_file()]
    else:
        return [p for p in path.glob("*") if p.is_file()]