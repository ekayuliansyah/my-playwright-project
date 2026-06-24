from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = "#first-name"
    LAST_NAME_INPUT = "#last-name"
    POSTAL_CODE_INPUT = "#postal-code"
    CONTINUE_BTN = "#continue"

    SUBTOTAL_LABEL = ".summary_subtotal_label"  # Lokator untuk label Subtotal
    TAX_LABEL = ".summary_tax_label"  # Lokator untuk label Tax
    TOTAL_LABEL = ".summary_total_label"  # Lokator untuk label Total
    FINISH_BTN = "#finish"  # Lokator untuk tombol Finishs
    COMPLETION_HEADER = ".complete-header"  # Lokator untuk header "THANK YOU FOR YOUR ORDER"
    ERROR_MESSAGE = "h3[data-test='error']"
    CANCEL_BTN = "#cancel"

    def fill_information(self, first_name, last_name, postal_code):
        self.fill(self.FIRST_NAME_INPUT, first_name)
        self.fill(self.LAST_NAME_INPUT, last_name)
        self.fill(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BTN)

    def get_subtotal_price(self) -> float:
        text = self.page.locator(self.SUBTOTAL_LABEL).text_content()
        return float(text.replace("Item total: $", ""))
    
    def get_tax_price(self) -> float:
        text = self.page.locator(self.TAX_LABEL).text_content()
        return float(text.replace("Tax: $", ""))
    
    def get_total_price(self) -> float:
        text = self.page.locator(self.TOTAL_LABEL).text_content()
        return float(text.replace("Total: $", ""))
    
    def click_finish(self):
        self.click(self.FINISH_BTN)

    def get_success_message(self) -> str:
        return self.page.locator(self.COMPLETION_HEADER)
    
    def get_error_message(self):
        return self.page.locator(self.ERROR_MESSAGE)
    
    def click_cancel(self):
        self.page.locator(self.CANCEL_BTN).click()