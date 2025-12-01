import pytest
from selene import browser
import requests


BASE_URL = "https://demowebshop.tricentis.com"
API_URL = f"{BASE_URL}/"
PRODUCT_SMARTPHONE = 43

@pytest.fixture
def setup_browser():
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.config.base_url = BASE_URL

    yield

    browser.quit()

@pytest.fixture(scope="function")
def api_session():
    session = requests.Session()

    yield session

    session.close()