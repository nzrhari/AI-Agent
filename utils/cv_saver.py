from pathlib import Path


def save_tailored_cv(tailored_cv: str) -> Path:
    output_folder = Path("data")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "latest_tailored_cv.txt"

    with file_path.open("w", encoding="utf-8") as file:
        file.write(tailored_cv)

    return file_path
    