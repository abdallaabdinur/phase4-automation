from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout(logged_in_page):

    inventory = InventoryPage(logged_in_page)

    checkout = CheckoutPage(logged_in_page)

    inventory.add_product_to_cart()

    inventory.open_cart()

    checkout.start_checkout()

    checkout.enter_customer_details()

    checkout.finish_checkout()

    expect(
        logged_in_page.get_by_text(
            "Thank you for your order!"
        )
    ).to_be_visible()
