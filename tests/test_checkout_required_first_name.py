from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_step_one_page import CheckoutStepOnePage


def test_checkout_required_first_name(page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    products_page = ProductsPage(page)

    products_page.add_backpack_to_cart()

    products_page.go_to_cart()

    cart_page = CartPage(page)

    cart_page.checkout()

    checkout_step_one_page = CheckoutStepOnePage(page)

    assert checkout_step_one_page.is_loaded()

    checkout_step_one_page.continue_to_step_two()

    assert checkout_step_one_page.get_error_message() == (
        "Error: First Name is required"
    )