from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_step_one_page import CheckoutStepOnePage
from pages.checkout_step_two_page import CheckoutStepTwoPage
from pages.checkout_complete_page import CheckoutCompletePage


def test_generate_pdf(page):

    # ---------- Login ----------

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    # ---------- Products ----------

    products_page = ProductsPage(page)

    assert products_page.is_loaded()

    products_page.add_backpack_to_cart()

    assert products_page.get_cart_count() == "1"

    products_page.go_to_cart()

    # ---------- Cart ----------

    cart_page = CartPage(page)

    assert cart_page.is_loaded()

    cart_page.checkout()

    # ---------- Checkout Step One ----------

    checkout_step_one_page = CheckoutStepOnePage(page)

    assert checkout_step_one_page.is_loaded()

    checkout_step_one_page.fill_checkout_information(
        "Daniel",
        "Martin",
        "08001"
    )

    checkout_step_one_page.continue_to_step_two()

    # ---------- Checkout Step Two ----------

    checkout_step_two_page = CheckoutStepTwoPage(page)

    assert checkout_step_two_page.is_loaded()

    assert checkout_step_two_page.get_product_name() == "Sauce Labs Backpack"
    assert checkout_step_two_page.get_product_price() == "$29.99"
    assert checkout_step_two_page.get_product_quantity() == "1"

    checkout_step_two_page.finish_checkout()

    # ---------- Checkout Complete ----------

    checkout_complete_page = CheckoutCompletePage(page)

    assert checkout_complete_page.is_loaded()

    assert checkout_complete_page.get_confirmation_text() == (
        "Thank you for your order!"
    )

    # ---------- Download PDF ----------

    download = checkout_complete_page.generate_pdf_order()

    assert download.path() is not None