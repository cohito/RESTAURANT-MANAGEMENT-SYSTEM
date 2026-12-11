"""Shared fixtures for the Playwright browser tests.

A real copy of the Flask web app is started in a background thread on a
free port, so the tests drive the website exactly as a user would.
Bills are written to a temporary file, so the real data/ folder is never
changed by testing.
"""

import os
import sys
import threading
from pathlib import Path

import pytest
from werkzeug.serving import make_server

# Make the project folder importable (app.py, restaurant.py, ...).
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

import app as web_app  # noqa: E402  (import after sys.path change)

SCREENSHOT_DIR = PROJECT_DIR / "tests" / "screenshots"


@pytest.fixture(scope="session")
def base_url(tmp_path_factory):
    """Start the web app once for the whole test session; return its URL."""
    web_app.BILLS_PATH = str(tmp_path_factory.mktemp("data") / "bills.csv")
    server = make_server("127.0.0.1", 0, web_app.app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture
def shot(page):
    """Return a helper that saves a full-page screenshot for the report."""
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

    def take(name):
        # Scroll to the top first, otherwise the sticky header is drawn
        # part-way down a full-page screenshot.
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(300)
        page.screenshot(path=str(SCREENSHOT_DIR / f"{name}.png"),
                        full_page=True)

    return take


@pytest.fixture(autouse=True)
def fresh_bills(base_url):
    """Start every test with an empty sales record.

    Depends on base_url so that BILLS_PATH already points at the
    temporary file and the real data/bills.csv is never deleted.
    """
    if os.path.exists(web_app.BILLS_PATH):
        os.remove(web_app.BILLS_PATH)
    yield
