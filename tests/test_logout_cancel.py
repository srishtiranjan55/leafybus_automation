import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_logout_cancel(logged_in_context):
    page = logged_in_context.new_page()
    page.goto(CONF.BASE_URL, timeout=60000)
    profile = page.locator("div.d-flex.align-items-center.gap-2").first
    expect(profile).to_be_visible()
    profile.click()
    page.locator("div.d-flex.align-items-center.justify-content-between", has_text="Settings").click()
    page.get_by_text("Log out", exact=True).click()
    page.get_by_role("button", name="Log out").click()
    page.get_by_text("Cancel", exact=True).click()
    expect(profile).to_be_visible()
    page.screenshot(path="logout.png")

