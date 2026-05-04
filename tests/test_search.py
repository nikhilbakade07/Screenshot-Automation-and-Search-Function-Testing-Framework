import pytest
import json
import os
from pages.search_page import SearchPage


def load_data():
    # This finds the absolute path to the 'test_data' folder relative to this file
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_path, "test_data", "search_data.json")

    if not os.path.exists(data_path):
        # Fallback: Create dummy data so the collection doesn't crash
        return [{"keyword": "Playwright", "expected": "valid"}]

    with open(data_path) as f:
        return json.load(f)


@pytest.mark.parametrize("test_case", load_data())
def test_search_functionality(page, test_case):
    search_page = SearchPage(page)
    search_page.navigate("https://google.com")

    duration = search_page.search_item(test_case['keyword'])
    assert duration < 3.0
