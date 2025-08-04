# scrape.py

from playwright.sync_api import sync_playwright
import os
import time

def scrape_chapter(url, save_dir="data"):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(f"[+] Opening: {url}")
        page.goto(url, timeout=60000)  # wait max 60 sec

        # Wait until main content loads
        page.wait_for_selector("body", timeout=10000)

        # Try to scroll to bottom to load full content (if lazy loading)
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(2)  # wait for content to load after scroll

        # Screenshot
        os.makedirs(save_dir, exist_ok=True)
        screenshot_path = os.path.join(save_dir, "screenshot.png")
        page.screenshot(path=screenshot_path, full_page=True)
        print(f"[✓] Screenshot saved: {screenshot_path}")

        # Try grabbing specific content container first
        try:
            content = page.inner_text("#mw-content-text")  # Specific to Wikisource
        except:
            content = page.inner_text("body")  # fallback

        # Save text
        text_path = os.path.join(save_dir, "chapter.txt")
        with open(text_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[✓] Chapter text saved: {text_path}")

        browser.close()

# Test
if __name__ == "__main__":
    test_url = "https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1"
    scrape_chapter(test_url)
