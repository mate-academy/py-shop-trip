from __future__ import annotations
import datetime
from dataclasses import dataclass
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from app.customer import Customer


@dataclass
class Shop:
    name: str
    location: list[int]
    products: dict

    def calc_products_cost(self, customer: Customer) -> float:
        price = 0
        for product, amount in customer.product_cart.items():
            price += amount * self.products[product]
        return round(price, 2)

    def print_check(self, customer: Customer) -> None:
        date = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(
            f"\nDate: {date}\n"
            f"Thanks, {customer.name}, for your purchase!\n"
            "You have bought:"
        )
        for product, amount in customer.product_cart.items():
            price = self.products[product] * amount
            print(f"{amount} {product}s for {price:g} dollars")
        print(
            f"Total cost is {self.calc_products_cost(customer)} dollars\n"
            "See you again!\n"
        )
