from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    page.goto("file:///app/theme.xml")
    page.screenshot(path="screenshot.png")
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
