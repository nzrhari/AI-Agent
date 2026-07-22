import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()


def analyze_latest_job() -> str:
    job_file = Path("data/latest_job.json")

    if not job_file.exists():
        return "No saved job posting found."

    with job_file.open("r", encoding="utf-8") as file:
        job_data = json.load(file)

    client = OpenAI()

    prompt = f"""
Analyze this job posting for resume tailoring.

Return:
1. Job title
2. Top required skills
3. Important ATS keywords
4. Main responsibilities
5. Experience the candidate should emphasize
6. Any missing qualifications or risks

Job posting:
{job_data["content"]}
"""

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt,
    )

    return response.output_text
    