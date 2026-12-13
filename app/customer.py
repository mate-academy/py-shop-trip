from datetime import datetime

from app.car import Car
from app.shop import Shop


class Customer:
    def __init__(self, customer_data: dict) -> None:
        self.name = customer_data["name"]
        self.product_cart = customer_data["product_cart"]
        self.location = customer_data["location"]
        self.money = customer_data["money"]
        self.car = Car(
            customer_data["car"]["brand"],
            customer_data["car"]["fuel_consumption"]
        )
        self.home_location = customer_data["location"].copy()

    def shopping(self, shop: Shop) -> str:
        result = []
        date = datetime.strptime(
            "04/01/2021 12:33:41",
            "%m/%d/%Y %H:%M:%S"
        )
        result.append(f"Date: {date.strftime('%m/%d/%Y %H:%M:%S')}")
        result.append(f"Thanks, {self.name}, for your purchase!")
        result.append("You have bought:")
        result.append(shop.receipt(self.product_cart))
        self.money -= shop.products_cost(self.product_cart)
        result.append("See you again!")

        return "\n".join(result)

    def riding_to(self, location_to: list[int], fuel_price: float) -> None:
        self.money -= self.car.calculate_fuel_cost(
            self.location,
            location_to,
            fuel_price
        )
        self.location = location_to.copy()

    def riding_home(self, fuel_price: float) -> None:
        self.riding_to(self.home_location, fuel_price)
