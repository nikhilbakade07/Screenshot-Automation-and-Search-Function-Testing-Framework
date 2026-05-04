import time

class SearchPage:
    def __init__(self, page):
        self.page = page
        self.search_input = "input[name='q']"
        self.results_selector = "#search .g" # Generic Google-style example
        self.no_results_selector = ".med"

    def navigate(self, url):
        self.page.goto(url)

    def search_item(self, keyword):
        start_time = time.time()
        self.page.fill(self.search_input, keyword)
        self.page.press(self.search_input, "Enter")
        self.page.wait_for_load_state("networkidle")
        return time.time() - start_time  # Return duration for Phase 6

    def get_results_count(self):
        return self.page.locator(self.results_selector).count()

    def get_no_results_text(self):
        return self.page.locator(self.no_results_selector).first.inner_text()
