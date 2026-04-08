import os
from playwright.sync_api import sync_playwright

def run_cuj(page):
    # For a blogger theme where a local server is unfeasible, we navigate directly to the xml file.
    file_url = f"file://{os.getcwd()}/theme.xml"
    page.goto(file_url)
    page.wait_for_timeout(500)

    # Take screenshot at the key moment
    page.screenshot(path="verification.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="verification_videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
