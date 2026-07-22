from playwright.sync_api import Page


def read_job_page(page: Page, url: str) -> dict[str, str]:
    page.goto(url, wait_until="domcontentloaded")
    page.wait_for_timeout(3000)

    title = page.title()
    body_text = page.locator("body").inner_text()

    return {
        "title": title,
        "url": url,
        "content": body_text,
    }
    