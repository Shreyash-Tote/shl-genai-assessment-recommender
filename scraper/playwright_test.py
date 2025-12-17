from playwright.sync_api import sync_playwright
import time

URL = "https://www.shl.com/solutions/products/product-catalog/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    # ✅ STEP 1: Create context with cookie consent
    context = browser.new_context()

    context.add_cookies([
        {
            "name": "CookieConsent",
            "value": "true",
            "domain": ".shl.com",
            "path": "/"
        },
        {
            "name": "CookieConsentBulkSetting",
            "value": "true",
            "domain": ".shl.com",
            "path": "/"
        }
    ])

    page = context.new_page()

    # ✅ STEP 2: Load page (no cookie banner now)
    print("Opening SHL catalog page...")
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    time.sleep(5)

    # ✅ STEP 3: Scroll to load all assessments
    for _ in range(15):
        page.mouse.wheel(0, 8000)
        time.sleep(2)

    # ✅ STEP 4: Extract visible assessment titles
    cards = page.locator("div").all()

    print("\nAssessment-like titles found:\n")
    count = 0
    for card in cards:
        text = card.inner_text().strip()
        if text and 2 <= len(text.split()) <= 6:
            print(text)
            count += 1
        if count == 20:
            break

    input("\nPress ENTER to close browser...")
    browser.close()
