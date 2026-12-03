class CheckoutPage:

    def __init__(self, page):
        self.page = page

    def start_checkout(self):
        self.page.get_by_role(
            "button",
            name="Checkout"
        ).click()

    def enter_customer_details(self):

        self.page.get_by_placeholder(
            "First Name"
        ).fill("Abdalla")

        self.page.get_by_placeholder(
            "Last Name"
        ).fill("Tester")

        self.page.get_by_placeholder(
            "Zip/Postal Code"
        ).fill("00100")

        self.page.get_by_role(
            "button",
            name="Continue"
        ).click()

    def finish_checkout(self):
        self.page.get_by_role(
            "button",
            name="Finish"
        ).click()
