import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_book_ticket_after_loging(logged_in_context):
    page = logged_in_context.new_page()
    page.goto(CONF.BASE_URL, timeout=60000)
    profile = page.locator("div.d-flex.align-items-center.gap-2").first
    expect(profile).to_be_visible()
    profile.click()
    page.locator("div.d-flex.align-items-center.justify-content-between", has_text="Bookings").click()
    page.get_by_role("button", name="Book Now !").click()
    
    page.get_by_placeholder("From").click()
    page.get_by_placeholder("From").fill("Delhi")
    page.locator("div.dropdownWrapper-item", has_text="Delhi").click()

    page.get_by_placeholder("To").click()
    page.get_by_placeholder("To").fill("Jaipur")
    page.locator("div.dropdownWrapper-item", has_text="Jaipur").click()

    page.get_by_alt_text("calendar").click()
    page.locator("abbr[aria-label='April 26, 2026']").click()

    page.get_by_role("button", name="Search").click()
    
    page.locator("div").filter(has_text="Seats Available").first.click()

    page.locator("text=Boarding Points").wait_for()
    # page.screenshot(path="nextimage1.png")
    page.locator("div.p-1.p-md-2.d-flex.align-items-center.justify-content-between").first.click()
    # page.screenshot(path="nextimage1.png")
    page.locator("div.btnLeafy", has_text="Next").click()
    # page.screenshot(path="nextimage2.png")

    page.locator("text=Dropping Points").wait_for()
    page.locator("div.p-1.p-md-2.d-flex.align-items-center.justify-content-between").first.click()
    # page.screenshot(path="nextimage3.png")
    page.locator("div.btnLeafy", has_text="Next").click()
    # page.screenshot(path="nextimage1.png")

    page.locator("input[type='email']").fill("srishti@example.com")
    page.locator("input[type='number']").fill("9693699670")
    # page.screenshot(path="nextimage6.png")
    
    available_seats = page.locator("button.pointer:not([disabled])")
    print("Available seats:", available_seats.count())
    expect(available_seats.first).to_be_visible()
    available_seats.first.click()
    # page.screenshot(path="seat_selected.png")

    page.get_by_placeholder("Name").fill("Srishti")
    page.get_by_placeholder("Age").fill("22")
    page.locator("img[alt='Female']").locator("..").click()
    page.get_by_role("button", name="Pay Now").click()
    
    page.screenshot(path="final.png")
    page.wait_for_timeout(10000)

    