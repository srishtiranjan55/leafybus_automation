import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_expired_otp(page):
    page.goto(CONF.BASE_URL, timeout=60000)

    page.get_by_role("button", name="Login").click()
    page.get_by_placeholder("Enter your number").fill(CONF.MOBILE_NUMBER)
    page.get_by_text("Get OTP").click()

    # wait until countdown reaches 0
    timer = page.get_by_text("Resend code in 0s")
    expect(timer).to_be_visible(timeout=70000)