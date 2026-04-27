import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_track_ticket_invalid_mobile(page):
    page.goto(CONF.BASE_URL, timeout=60000)
    page.get_by_text("Track Ticket", exact=True).click()
    # page.wait_for_timeout(10000)
    page.get_by_placeholder("Please enter the LEAFYBUS Booking PNR").fill("100200")
    page.get_by_placeholder("Please enter the mobile number").fill("9876543210")
    page.get_by_role("button", name="Track Details").click()
    error = page.get_by_role("status")
    expect(page.get_by_text("Mobile number not found.")).to_be_visible()
    page.screenshot(path="final1.png")