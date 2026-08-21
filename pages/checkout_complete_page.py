from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):

    # ---------- Page ----------

    URL = "https://www.saucedemo.com/checkout-complete.html"

    TITLE = ".title"

    # ---------- Confirmation ----------

    CONFIRMATION_TEXT = '[data-test="complete-header"]'

    # ---------- Buttons ----------

    PDF_ORDER_BUTTON = '[data-test="generate-pdf-order"]'
    BACK_TO_PRODUCTS_BUTTON = '[data-test="back-to-products"]'

    # ---------- Checks ----------

    def is_loaded(self):
        return self.page.locator(self.TITLE).is_visible()

    # ---------- Getters ----------

    def get_confirmation_text(self):
        return self.page.locator(self.CONFIRMATION_TEXT).text_content()

    # ---------- Actions ----------

    def generate_pdf_order(self):
        with self.page.expect_download() as download_info:
            self.page.click(self.PDF_ORDER_BUTTON)

        return download_info.value

    def back_to_products(self):
        self.page.click(self.BACK_TO_PRODUCTS_BUTTON)