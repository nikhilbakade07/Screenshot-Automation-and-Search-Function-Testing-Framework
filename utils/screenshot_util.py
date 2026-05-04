import json
import logging


def capture_pages(browser_context, url_file):
    with open(url_file, "r") as f:
        urls = json.load(f)

    page = browser_context.new_page()
    for url in urls:
        try:
            # Sync navigation
            page.goto(url, timeout=15000)
            name = url.replace("https://", "").replace("/", "_").replace(".", "_")
            page.screenshot(path=f"screenshots/{name}.png", full_page=True)
            logging.info(f"Successfully captured: {url}")
        except Exception as e:
            logging.error(f"Error capturing {url}: {str(e)}")
