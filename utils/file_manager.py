import json
from pathlib import Path


def save_job_data(job_data: dict[str, str]) -> Path:
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    file_path = data_folder / "latest_job.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(job_data, file, ensure_ascii=False, indent=2)

    return file_path
    