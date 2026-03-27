from playwright.sync_api import sync_playwright

def run_cuj(page):
    page.goto("file:///app/theme.xml")  # local file
    page.wait_for_timeout(500)

    # Note: Because this is a raw XML file, playwright won't be able to "click" buttons
    # as they won't render properly as an HTML UI without Blogger's parsing engine.
    # However, we can take a screenshot of the raw XML to verify it loaded.
    page.screenshot(path="/app/verification/screenshots/verification.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/app/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()