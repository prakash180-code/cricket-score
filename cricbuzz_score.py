from playwright.sync_api import sync_playwright, TimeoutError
from pathlib import Path

URL = "https://www.cricbuzz.com/cricket-match/live-scores"

SCORE_SELECTOR = (
    'a[href*="/live-cricket-scores/"] '
    'span[class*="font-medium"][class*="w-1/2"]'
)

# Change to True when testing headless mode
HEADLESS = True


def main():

    with sync_playwright() as p:

        browser = p.firefox.launch(
    headless=True
)

        page = browser.new_page(
            viewport={"width": 1366, "height": 768}
        )

        try:
            print("Opening Cricbuzz...")

            page.goto(
                URL,
                wait_until="domcontentloaded",
                timeout=45000
            )

            # Check for website access restrictions
            if "Access Denied" in page.title():
                print("\nCricbuzz has denied access.")
                print("Headless testing could not be completed.")

                page.screenshot(path="debug_headless.png",
                                full_page=True)
                return

            # Wait for score element
            score_element = page.locator(SCORE_SELECTOR).first

            score_element.wait_for(
                state="visible",
                timeout=30000
            )

            # Get match information
            match_link = score_element.locator(
                "xpath=ancestor::a[1]"
            )

            match_name = match_link.get_attribute("title")

            scores = match_link.locator(
                'span[class*="font-medium"][class*="w-1/2"]'
            ).all_inner_texts()

            if not scores:
                print("No live score available.")
                return

            print("\n========== LIVE CRICKET SCORE ==========")
            print("Match:", match_name)

            for i, score in enumerate(scores, 1):
                print(f"Score {i}:", score.strip())

            print("========================================")

            # Save screenshot
            screenshot_path = Path("score.png")

            page.screenshot(
                path=str(screenshot_path),
                full_page=True
            )

            print("\nScreenshot saved:",
                  screenshot_path.resolve())

        except TimeoutError:

            print("\nNo score element found within timeout.")

            print("Page title:", page.title())
            print("Current URL:", page.url)

            page.screenshot(
                path="debug_headless.png",
                full_page=True
            )

            print("Debug screenshot saved.")

        finally:
            browser.close()


if __name__ == "__main__":
    main()