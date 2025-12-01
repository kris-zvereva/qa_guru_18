import allure
from allure_commons.types import AttachmentType

from pages.cart_page import CartPage

from selene import browser


@allure.title('Verify adding 1 product to cart')
@allure.description('Add 1 product via API. Verify cart content via UI')
def test_one_product_to_cart(setup_browser, api_session):
    cart = CartPage()

    with allure.step('Add product via API'):
        cart.add_product_to_cart(api_session, product_id=43, quantity=1)
        nop_customer = api_session.cookies.get("Nop.customer")
        allure.attach(body=nop_customer, name="User ID from Cookie", attachment_type=AttachmentType.TEXT)

    with allure.step('Open cart page'):
        cart.open()

    with allure.step('Transfer session from API request to browser'):
        cart.add_cookie(api_session)
        browser.driver.refresh()

    with allure.step('Take screenshot of filled cart'):
        png = browser.driver.get_screenshot_as_png()
        allure.attach(body=png, name='Cart with added product', attachment_type=AttachmentType.PNG)

    with allure.step('Verify product name is "Smartphone"'):
        cart.check_product_name("Smartphone")

    with allure.step('Verify product quantity is 1'):
        cart.check_quantity("1")

    with allure.step('Verify total price is 100.00'):
        cart.check_product_total_price("100.0")


@allure.title('Verify adding 1 product to cart twice')
@allure.description('Add 1 product with quantity=2 via API. Verify cart content via UI')
def test_add_two_products_to_cart(setup_browser, api_session):
    cart = CartPage()

    with allure.step('Add product with quantity=2 via API'):
        cart.add_product_to_cart(api_session,product_id=43,quantity=2)
        nop_customer = api_session.cookies.get("Nop.customer")
        allure.attach(body=nop_customer, name="User ID from Cookie", attachment_type=AttachmentType.TEXT)

    with allure.step('Open cart page'):
        cart.open()

    with allure.step('Transfer session from API request to browser'):
        cart.add_cookie(api_session)
        browser.driver.refresh()

    with allure.step('Take screenshot of filled cart'):
        png = browser.driver.get_screenshot_as_png()
        allure.attach(body=png, name='Cart with added products', attachment_type=AttachmentType.PNG)

    with allure.step('Verify product name is "Smartphone"'):
        cart.check_product_name("Smartphone")

    with allure.step('Verify product quantity is 2'):
        cart.check_quantity("2")

    with allure.step('Verify total price is 200.00'):
        cart.check_product_total_price("200.0")