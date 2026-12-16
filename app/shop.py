from dataclasses import dataclass
import datetime
from app.customer import Customer


@dataclass
class Shop:
    name: str
    location: list
    products: dict

    def calculate_product_cost(self, product_cart: dict) -> float | int:
        total_cost = 0
        for key, value in product_cart.items():
            total_cost += self.products[key] * value
        return round(total_cost, 2)

    def get_receipt(self, customer: Customer) -> None:
        now = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(f"Date: {now}")
        print(f"Thanks, {customer.name}, for your purchase!")
        print("You have bought:")

        for product, quantity in customer.product_cart.items():
            print(f"{quantity} {product}s for "
                  f"{self.products[product] * quantity:g} "
                  f"dollars")

        print(f"Total cost is "
              f"{self.calculate_product_cost(customer.product_cart)} dollars")
        print("See you again!")
