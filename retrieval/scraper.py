

from playwright.sync_api import sync_playwright
import re


# =========================================================
#  CLEAN EXTRACTED TEXT
# =========================================================

def clean_scraped_text(text):

    #  REMOVE EXTRA SPACES
    text = re.sub(r"\s+", " ", text)

    #  REMOVE MANY SPECIAL CHARACTERS
    text = re.sub(r"[^\w\s\-\.\,\:\;/()%°]", " ", text)

    #  REMOVE REPEATED SPACES AGAIN
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# =========================================================
#  MAIN SCRAPER
# =========================================================

def scrape_website(url):

    try:

        print(f"\n SCRAPING: {url}")

        with sync_playwright() as p:

            browser = p.chromium.launch(

                headless=True

            )

            page = browser.new_page(

                viewport={
                    "width": 1280,
                    "height": 720
                }

            )

            # =========================================================
            #  LOAD PAGE
            # =========================================================

            page.goto(

                url,

                timeout=90000,

                wait_until="domcontentloaded"

            )

            #  WAIT EXTRA FOR DYNAMIC CONTENT
            page.wait_for_timeout(3000)

            # =========================================================
            #  REMOVE POPUPS / COOKIE BANNERS
            # =========================================================

            popup_selectors = [

                "button:has-text('Accept')",
                "button:has-text('I Agree')",
                "button:has-text('Allow')",
                "button:has-text('Close')",
                "button:has-text('Got it')"

            ]

            for selector in popup_selectors:

                try:
                    page.locator(selector).click(timeout=1000)
                except:
                    pass

            # =========================================================
            #  REMOVE LOW VALUE TAGS
            # =========================================================

            low_value_tags = [

                "nav",
                "footer",
                "header",
                "aside",
                "script",
                "style",
                "noscript"

            ]

            for tag in low_value_tags:

                try:

                    page.locator(tag).evaluate_all(
                        "elements => elements.forEach(el => el.remove())"
                    )

                except:
                    pass

            # =========================================================
            #  EXTRACT TEXT
            # =========================================================

            body_text = page.locator("body").inner_text()

            browser.close()

            # =========================================================
            # CLEAN TEXT
            # =========================================================

            cleaned_text = clean_scraped_text(body_text)

            #  MINIMUM CONTENT FILTER
            if len(cleaned_text.split()) < 100:

                print(" Very small content skipped")
                return None

            print(f"SCRAPED WORDS: {len(cleaned_text.split())}")

            return cleaned_text

    except Exception as e:

        print(f" SCRAPE ERROR: {e}")

        return None