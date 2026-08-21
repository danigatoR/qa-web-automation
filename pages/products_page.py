from pages.base_page import BasePage


class ProductsPage(BasePage):

    URL = "https://www.saucedemo.com/inventory.html"

    TITLE = ".title"

    SHOPPING_CART_LINK = '[data-test="shopping-cart-link"]'

    BACKPACK_BUTTON = '[data-test="add-to-cart-sauce-labs-backpack"]'

    CART_BADGE = '[data-test="shopping-cart-badge"]'

    REMOVE_BUTTON = '[data-test="remove-sauce-labs-backpack"]'


    def is_loaded(self):
        return self.page.locator(self.TITLE).is_visible()

    def add_backpack_to_cart(self):
        self.page.click(self.BACKPACK_BUTTON)

    def get_cart_count(self):

        cart_badge = self.page.locator(self.CART_BADGE)

        if cart_badge.is_visible():
            return cart_badge.text_content()

        return "0"

    def go_to_cart(self):
        self.page.click(self.SHOPPING_CART_LINK)
        
    def remove_backpack(self):
        self.page.click(self.REMOVE_BUTTON)