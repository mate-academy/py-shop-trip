import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.customer import Customer


class Shop:
    def __init__(
        self, name: str, location: list, products: dict
    ) -> None:
        self.name = name
        self.location = location
        self.products = products

    def print_receipt(self, customer: "Customer") -> None:
        print(
            "Date: "
            + datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        )
        print(f"Thanks, {customer.name}, for your purchase!")
        print("You have bought:")
        total = 0
        for product, quantity in customer.product_cart.items():
            price = round(self.products[product] * quantity, 2)
            total = round(total + price, 2)
            print(f"{quantity} {product}s for {price:g} dollars")
        print(f"Total cost is {total:g} dollars")
        print("See you again!")
