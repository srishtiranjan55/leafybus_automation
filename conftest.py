import time

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, expect
from conf import CONF

@pytest.fixture(scope="session")
def logged_in_context(browser: Browser) -> BrowserContext:
    """Create a persistent browser context with login - ONCE per session"""
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
    page = context.new_page()

    page.goto(CONF.BASE_URL, timeout=60000)
    page.get_by_role("button", name="Login").click()
    page.wait_for_load_state("networkidle")
    page.get_by_placeholder("Enter your number").fill(CONF.MOBILE_NUMBER)
    page.wait_for_timeout(1000)
    page.get_by_text("Get OTP").click()

    otp_boxes = page.locator("input.inputOTP")

    while True:
        values = [otp_boxes.nth(i).input_value() for i in range(6)]
        if all(len(v) == 1 for v in values):
            break
        time.sleep(0.5)

    page.locator("button[type='submit']").click()
    page.wait_for_load_state("networkidle")

    yield context
    context.close()

@pytest.fixture(scope="function")
def location_page(browser):
    context = browser.new_context(
        permissions=["geolocation"],
        geolocation={
            "latitude": 28.6139,
            "longitude": 77.2090
        }
    )

    page = context.new_page()
    yield page
    context.close()

