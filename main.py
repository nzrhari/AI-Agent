from agents.browser_agent import open_browser
from agents.cv_tailor import tailor_cv
from agents.job_analyzer import analyze_latest_job
from utils.analysis_saver import save_analysis
from utils.cv_saver import save_tailored_cv
from utils.docx_saver import save_tailored_cv_docx


def main() -> None:
    job_url = input("Paste the job URL: ").strip()

    if not job_url:
        print("No URL provided.")
        return

    open_browser(job_url)

    print("\nANALYZING JOB WITH AI...\n")
    analysis = analyze_latest_job()

    print("\nJOB ANALYSIS:\n")
    print(analysis)

    analysis_file = save_analysis(analysis)

    print("\nANALYSIS SAVED TO:")
    print(analysis_file)

    print("\nTAILORING CV WITH AI...\n")
    tailored_cv = tailor_cv()

    print("\nTAILORED CV:\n")
    print(tailored_cv)

    txt_file = save_tailored_cv(tailored_cv)
    docx_file = save_tailored_cv_docx(tailored_cv)

    print("\nTAILORED CV SAVED TO:")
    print(txt_file)
    print(docx_file)


if __name__ == "__main__":
    main()
    