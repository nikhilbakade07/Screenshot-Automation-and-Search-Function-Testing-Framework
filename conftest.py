import pytest
import logging
import os
from datetime import datetime


# Setup logging with directory check
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    # Fix: Ensure the 'logs' directory exists
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(os.path.join(log_dir, "automation.log")),
            logging.StreamHandler()
        ]
    )


# Screenshot on Failure Hook
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # Fix: Ensure 'screenshots' directory exists
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

        page = item.funcargs.get("page")
        if page:
            now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            path = f"screenshots/fail_{item.name}_{now}.png"
            page.screenshot(path=path)
            logging.error(f"Test failed: {item.name}. Screenshot saved to {path}")
