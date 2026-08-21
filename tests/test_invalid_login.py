from pages.login_page import LoginPage


def test_invalid_login(page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        "coco",
        "loco"
    )

    assert login_page.get_error_message() == (
        "Epic sadface: Username and password do not match any user in this service"
    )