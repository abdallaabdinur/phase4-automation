from playwright.sync_api import expect

from pages.inventory_page import InventoryPage


def test_add_product_to_cart(logged_in_page):

    inventory = InventoryPage(logged_in_page)

    inventory.add_product_to_cart()

    inventory.open_cart()

    expect(
        logged_in_page.get_by_text(
            "Sauce Labs Backpack"
        )
    ).to_be_visible()
