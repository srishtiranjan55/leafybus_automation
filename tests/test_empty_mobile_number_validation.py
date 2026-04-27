import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_empty_mobile_number_validation(page):
    page.goto(CONF.BASE_URL, timeout=60000)
    
    page.get_by_role("button", name="Login").click()
    page.get_by_text("Get OTP").click()
    error = page.locator("span.text-danger")
    expect(error).to_be_visible()


    