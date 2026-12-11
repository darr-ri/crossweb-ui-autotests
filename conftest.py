import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

load_dotenv()

@pytest.fixture
def logged_in_page(page: Page):
    page.goto(os.getenv("BASE_URL"))
    page.locator('input[name="username"]').fill(os.getenv("TEST_USER"))
    page.locator('input[name="password"]').fill(os.getenv("TEST_PASSWORD"))
    page.get_by_role("button", name="Войти").click()
    yield page
