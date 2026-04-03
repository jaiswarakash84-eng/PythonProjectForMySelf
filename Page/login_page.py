import pytest
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self,page):
        self.page = page
        self.login_link = page.locator("#login2")
        self.username = page.locator("#loginusername")
        self.password = page.locator("#loginpassword")
        self.login_button = page.locator("button[onclick='logIn()']")
        self.logged_user = page.locator("#nameofuser")


    #Action
    def open_browser(self):
        self.page.goto("https://www.demoblaze.com/")

    def login_link_page(self):
        self.login_link.click()

    def enter_username(self,username):
        self.username.fill(username)

    def enter_password(self,password):
        self.password.fill(password)

    def enter_login_button(self):
        self.login_button.click()

    def logged_user_page(self):
        return self.logged_user