import re
import time 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_invalid_otp(page):
    page.goto(CONF.BASE_URL, timeout=60000)
    page.get_by_role("button", name="Login").click() 
    page.get_by_placeholder("Enter your number").fill(CONF.MOBILE_NUMBER)
    page.wait_for_timeout(1000)
    page.get_by_text("Get OTP").click()

    otp_boxes = page.locator("input.inputOTP")

    while True:
        values = [otp_boxes.nth(i).input_value() for i in range(6)]
        if all(len(v) == 1 for v in values):
            break
        time.sleep(0.5)
    
    submit_btn = page.locator("button[type='submit']")
    submit_btn.click()

    # IMPORTANT -> wait for backend response
    expect(submit_btn).to_contain_text("Login", timeout=15000)

    # now invalid toast
    invalid_msg = page.get_by_text("Invalid OTP.")
    expect(invalid_msg).to_be_visible(timeout=10000)
    page.screenshot(path="invalid_otp_toast3.png")