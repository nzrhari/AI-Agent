from pathlib import Path


def save_analysis(analysis: str) -> Path:
    output_folder = Path("data")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "latest_analysis.txt"

    with file_path.open("w", encoding="utf-8") as file:
        file.write(analysis)

    return file_path
    