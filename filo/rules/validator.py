from pathlib import Path


AUDIO_EXTENSIONS = {".mp3", ".wav", ".flac"}
VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mpg"}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif"}


def filter_files_exist(files: list[Path]) -> list[Path]:
    return [f for f in files if f.exists()]

def filter_file_extension(files: list[Path]) -> dict[str, list[Path]]:
    classified = {
        "audio": [],
        "video": [],
        "image": [],
        "other": [],
    }

    for file in files:
        extension = file.suffix.lower()

        if extension in AUDIO_EXTENSIONS:
            classified["audio"].append(file)

        elif extension in VIDEO_EXTENSIONS:
            classified["video"].append(file)

        elif extension in IMAGE_EXTENSIONS:
            classified["image"].append(file)

        else:
            classified["other"].append(file)

    return classified