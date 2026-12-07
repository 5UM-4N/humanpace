from playwright.sync_api import sync_playwright

from humanpace import Human

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")
    human = Human(page, seed=1, typo_rate=0.03)
    human.click("a")
    browser.close()
