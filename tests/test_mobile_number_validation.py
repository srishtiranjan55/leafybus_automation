import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_mobile_number_validation(page):
    page.goto(CONF.BASE_URL, timeout=60000)
    page.get_by_role("button", name="Login").click()

    mobile_input = page.get_by_placeholder("Enter your number")
    mobile_input.fill("12345")
    page.wait_for_timeout(3000)
    
    error = page.locator("span.text-danger")
    expect(error).to_be_visible()
    expect(error).to_have_text("Please enter valid number")

    mobile_input.clear()
    page.wait_for_timeout(3000)
    mobile_input.fill("9876543210")
    page.wait_for_timeout(3000)

    expect(error).not_to_be_visible()
    
