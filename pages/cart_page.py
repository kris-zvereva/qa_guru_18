import json

import allure
from allure_commons.types import AttachmentType
from selene import browser, have

API_URL = "https://demowebshop.tricentis.com/"
PRODUCT_NAME = '.product-name'
QUANTITY_INPUT = '.qty-input'
PRODUCT_SUBTOTAL = '.product-subtotal'


class CartPage():

    def open(self):
        browser.open('/cart')

    def add_cookie(self, session):
        for cookie in session.cookies:
            browser.driver.add_cookie({
                'name': cookie.name,
                'value': cookie.value,
                'path': '/'
            })
        browser.driver.refresh()

    def check_product_name(self, product_name):
        browser.element(PRODUCT_NAME).should(have.text(product_name))


    def check_quantity(self, quantity):
        browser.element(QUANTITY_INPUT).should(have.value(quantity))

    def check_product_total_price(self, total_price):
        browser.element(PRODUCT_SUBTOTAL).should(have.text(total_price))


    def add_product_to_cart(self, session, product_id, quantity=1, attributes=None):
        payload = {f"addtocart_{product_id}.EnteredQuantity": quantity}

        if attributes:
            payload.update(attributes)

        response = session.post(
            f"{API_URL}addproducttocart/details/{product_id}/1",
            data=payload
        )
        body = response.json()
        allure.attach(
            body=json.dumps(payload, indent=2),
            name="Request Payload",
            attachment_type=AttachmentType.JSON
        )
        allure.attach(
            body=json.dumps(body, indent=2),
            name="API Response",
            attachment_type=AttachmentType.JSON
        )
        return response
