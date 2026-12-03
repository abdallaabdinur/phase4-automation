class InventoryPage:

    def __init__(self, page):
        self.page = page

    def add_product_to_cart(self):
        self.page.get_by_role(
            "button",
            name="Add to cart"
        ).first.click()

    def open_cart(self):
        self.page.locator(
            '[data-test="shopping-cart-link"]'
        ).click()
