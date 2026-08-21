from pages.base_page import BasePage


class CheckoutStepOnePage(BasePage):

    # ---------- Page ----------

    URL = "https://www.saucedemo.com/checkout-step-one.html"

    TITLE = ".title"

    # ---------- User information ----------

    FIRST_NAME = '[data-test="firstName"]'
    LAST_NAME = '[data-test="lastName"]'
    POSTAL_CODE = '[data-test="postalCode"]'

    # ---------- Error ----------

    ERROR_MESSAGE = '[data-test="error"]'

    # ---------- Buttons ----------

    CANCEL_BUTTON = '[data-test="cancel"]'
    CONTINUE_BUTTON = '[data-test="continue"]'

    # ---------- Checks ----------

    def is_loaded(self):
        return self.page.locator(self.TITLE).is_visible()

    # ---------- Getters ----------

    def get_first_name(self):
        return self.page.locator(self.FIRST_NAME).input_value()

    def get_last_name(self):
        return self.page.locator(self.LAST_NAME).input_value()

    def get_postal_code(self):
        return self.page.locator(self.POSTAL_CODE).input_value()

    def get_error_message(self):
        return self.page.locator(self.ERROR_MESSAGE).text_content()

    # ---------- Actions ----------

    def fill_checkout_information(self, first_name, last_name, postal_code):
        self.page.fill(self.FIRST_NAME, first_name)
        self.page.fill(self.LAST_NAME, last_name)
        self.page.fill(self.POSTAL_CODE, postal_code)

    def cancel_operation(self):
        self.page.click(self.CANCEL_BUTTON)

    def continue_to_step_two(self):
        self.page.click(self.CONTINUE_BUTTON)