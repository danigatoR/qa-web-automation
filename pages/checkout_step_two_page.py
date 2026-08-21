from pages.base_page import BasePage


class CheckoutStepTwoPage(BasePage):

    # ---------- Page ----------

    URL = "https://www.saucedemo.com/checkout-step-two.html"

    TITLE = ".title"

    # ---------- Product information ----------

    PRODUCT_NAME = '[data-test="inventory-item-name"]'
    PRODUCT_PRICE = '[data-test="inventory-item-price"]'
    PRODUCT_QUANTITY = '[data-test="item-quantity"]'

    # ---------- Order summary ----------

    PAYMENT_INFO = '[data-test="payment-info-value"]'
    SHIPPING_INFO = '[data-test="shipping-info-value"]'
    SUBTOTAL = '[data-test="subtotal-label"]'
    TAX = '[data-test="tax-label"]'
    TOTAL = '[data-test="total-label"]'

    # ---------- Buttons ----------

    CANCEL_BUTTON = '[data-test="cancel"]'
    FINISH_BUTTON = '[data-test="finish"]'

    # ---------- Checks ----------

    def is_loaded(self):
        return self.page.locator(self.TITLE).is_visible()

    # ---------- Product getters ----------

    def get_product_name(self):
        return self.page.locator(self.PRODUCT_NAME).text_content()

    def get_product_price(self):
        return self.page.locator(self.PRODUCT_PRICE).text_content()

    def get_product_quantity(self):
        return self.page.locator(self.PRODUCT_QUANTITY).text_content()

    # ---------- Summary getters ----------

    def get_payment_info(self):
        return self.page.locator(self.PAYMENT_INFO).text_content()

    def get_shipping_info(self):
        return self.page.locator(self.SHIPPING_INFO).text_content()

    def get_subtotal(self):
        return self.page.locator(self.SUBTOTAL).text_content()

    def get_tax(self):
        return self.page.locator(self.TAX).text_content()

    def get_total(self):
        return self.page.locator(self.TOTAL).text_content()

    # ---------- Actions ----------

    def cancel_checkout(self):
        self.page.click(self.CANCEL_BUTTON)

    def finish_checkout(self):
        self.page.click(self.FINISH_BUTTON)