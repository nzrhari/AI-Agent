from playwright.sync_api import sync_playwright

from agents.job_reader import read_job_page
from utils.file_manager import save_job_data


def open_browser(url: str) -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        job_data = read_job_page(page, url)
        saved_file = save_job_data(job_data)

        print("\nJOB TITLE:")
        print(job_data["title"])

        print("\nJOB URL:")
        print(job_data["url"])

        print("\nCONTENT PREVIEW:")
        print(job_data["content"][:1000])

        print("\nSAVED TO:")
        print(saved_file)

        browser.close()
        