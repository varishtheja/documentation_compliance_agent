from playwright.sync_api import sync_playwright

def extract_ui():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://white-cliff-0bca3ed00.1.azurestaticapps.net/")

        page.wait_for_load_state("networkidle")

        page.wait_for_load_state("networkidle")
        
        print(page.title())

        # page.fill('input[type="email"]', "admin@gmail.com")
        
        # page.fill('input[type="password"]', "password")

        # page.click('button[type="submit"]')

        page.wait_for_timeout(5000)
        
        text = page.locator("body").inner_text()

        with open("data/live_ui.txt", "w", encoding="utf-8") as file:
             file.write(text)

        print("✅ Live UI text extracted!")

        page.screenshot(path="screenshots/homepage.png", full_page=True)

        print("✅ Screenshot captured successfully!")

        browser.close()

extract_ui()