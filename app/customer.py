from app.car import Car
from app.shop import Shop


class Customer:
    def __init__(
        self,
        name: str,
        product_cart: dict,
        location: list,
        money: float,
        car: Car
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.location = location
        self.home_location = location.copy()
        self.money = money
        self.car = car

    def calculate_trip_cost(
        self,
        shop: Shop,
        fuel_price: float
    ) -> float:
        fuel_cost = self.car.calculate_fuel_cost(
            self.home_location,
            shop.location,
            fuel_price
        )

        products_cost = shop.calculate_products_cost(
            self.product_cart
        )

        return fuel_cost * 2 + products_cost
