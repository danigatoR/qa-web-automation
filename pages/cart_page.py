from pages.base_page import BasePage


class CartPage(BasePage):

    # ---------- Page ----------

    URL = "https://www.saucedemo.com/cart.html"

    TITLE = ".title"

    # ---------- Product information ----------

    PRODUCT_NAME = '[data-test="inventory-item-name"]'
    PRODUCT_PRICE = '[data-test="inventory-item-price"]'
    PRODUCT_QUANTITY = '[data-test="item-quantity"]'

    # ---------- Buttons ----------

    REMOVE_BUTTON = '[data-test="remove-sauce-labs-backpack"]'
    CONTINUE_SHOPPING_BUTTON = '[data-test="continue-shopping"]'
    CHECKOUT_BUTTON = '[data-test="checkout"]'

    # ---------- Checks ----------

    def is_loaded(self):
        return self.page.locator(self.TITLE).is_visible()

    # ---------- Getters ----------

    def get_product_name(self):
        return self.page.locator(self.PRODUCT_NAME).text_content()

    def get_product_price(self):
        return self.page.locator(self.PRODUCT_PRICE).text_content()

    def get_product_quantity(self):
        return self.page.locator(self.PRODUCT_QUANTITY).text_content()

    # ---------- Actions ----------

    def remove_backpack(self):
        self.page.click(self.REMOVE_BUTTON)

    def continue_shopping(self):
        self.page.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self):
        self.page.click(self.CHECKOUT_BUTTON)