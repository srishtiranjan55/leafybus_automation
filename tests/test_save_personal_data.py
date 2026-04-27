import re 
from playwright.sync_api import expect,Page, BrowserContext
from conf import CONF

def test_save_personal_data(logged_in_context):
    First_Name = f"Srishti"
    Last_Name = f"Ranjan"
    Email = f"srishti.ranjan@example.com"

    page = logged_in_context.new_page()
    page.goto(CONF.BASE_URL, timeout=60000)
    page.locator("div.d-flex.align-items-center.gap-2", has_text="Srishti Ranjan").click()
    page.get_by_placeholder("Please enter your first name").fill(First_Name)
    page.get_by_placeholder("Please enter your last name").fill(Last_Name)
    page.get_by_placeholder("Please enter your email").fill(Email)
    page.get_by_text("Female", exact=True).click()
    page.get_by_role("button", name="Save Details").click()
    page.screenshot(path="logout.png")

