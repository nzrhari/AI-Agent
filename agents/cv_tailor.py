from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def tailor_cv() -> str:
    master_cv_file = Path("data/master_cv.txt")
    job_analysis_file = Path("data/latest_analysis.txt")
    job_posting_file = Path("data/latest_job.json")

    if not master_cv_file.exists():
        return "Master CV file not found."

    if not job_analysis_file.exists():
        return "Job analysis file not found."

    if not job_posting_file.exists():
        return "Job posting file not found."

    master_cv = master_cv_file.read_text(encoding="utf-8")
    job_analysis = job_analysis_file.read_text(encoding="utf-8")
    job_posting = job_posting_file.read_text(encoding="utf-8")

    client = OpenAI()

    prompt = f"""
You are an expert resume writer and ATS specialist.

Create a tailored resume for the job posting below using only the candidate's real experience from the master CV.

Rules:
- Do not invent experience, certifications, tools, metrics, or achievements.
- Keep the resume ATS-friendly.
- Use standard section headings.
- Match important job keywords naturally.
- Rewrite the professional summary, skills, and experience bullets for this specific role.
- Keep the language professional and clear.
- Preserve truthful dates, employers, and job titles.
- Return the full tailored resume text only.

MASTER CV:
{master_cv}

JOB ANALYSIS:
{job_analysis}

JOB POSTING:
{job_posting}
"""

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt,
    )

    return response.output_text
    