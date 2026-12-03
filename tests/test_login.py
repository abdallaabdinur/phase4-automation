from playwright.sync_api import expect

from pages.login_page import LoginPage


def test_valid_login(page):

    login = LoginPage(page)

    login.navigate()

    login.login(
        "standard_user",
        "secret_sauce"
    )

    expect(
        page.get_by_text("Products")
    ).to_be_visible()
