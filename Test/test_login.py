import pytest
from playwright.sync_api import Page, expect

from Page.login_page import LoginPage

def test_login_page(page:Page):
    login_page = LoginPage(page)

    login_page.open_browser()
    login_page.login_link_page()
    login_page.enter_username("akax")
    login_page.enter_password("akax@123")
    login_page.enter_login_button()

    expect(login_page.logged_user_page()).to_be_visible()
