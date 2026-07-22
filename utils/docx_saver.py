from pathlib import Path

from docx import Document


def save_tailored_cv_docx(tailored_cv: str) -> Path:
    output_folder = Path("data")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "latest_tailored_cv.docx"

    document = Document()

    for line in tailored_cv.splitlines():
        clean_line = line.strip()

        if not clean_line:
            document.add_paragraph()
        elif clean_line.isupper() and len(clean_line) < 60:
            document.add_heading(clean_line.title(), level=1)
        elif clean_line.startswith(("-", "•")):
            document.add_paragraph(clean_line.lstrip("-• ").strip(), style="List Bullet")
        else:
            document.add_paragraph(clean_line)

    document.save(file_path)

    return file_path
    