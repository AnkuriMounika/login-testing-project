from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Open your local HTML file
        page.goto("file:///C:/Users/DELL/OneDrive/Documents/Desktop/login_project/index.html")

        # Test Case 1: Empty fields
        page.click("button")
        print("Test 1:", page.inner_text("#message"))

        # Test Case 2: Invalid login
        page.fill("#username", "wrong")
        page.fill("#password", "wrong")
        page.click("button")
        print("Test 2:", page.inner_text("#message"))

        # Test Case 3: Valid login
        page.fill("#username", "admin")
        page.fill("#password", "1234")
        page.click("button")
        print("Test 3:", page.inner_text("#message"))
        
        # Test Case 4: Short password
        page.fill("#username", "admin")
        page.fill("#password", "12")
        page.click("button")
        print("Test 4:", page.inner_text("#message"))

        browser.close()

test_login()