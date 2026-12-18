import math

from app.car import Car
from app.shop import Shop


class Customer:
    def __init__(
            self,
            name: str,
            product_cart: dict[str, int],
            location: list[int],
            money: int | float,
            car: Car,
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.location = location
        self.money = money
        self.car = car

    def calculate_distance(self, shop_location: list[int]) -> float:
        return math.dist(self.location, shop_location)

    def calculate_trip_cost(
            self,
            fuel_price: float,
            shop: Shop
    ) -> float:
        fuel_cost = self.car.calculate_fuel_cost(
            self.calculate_distance(shop.location),
            fuel_price
        )
        products_cost = shop.calculate_products_cost(self.product_cart)

        return products_cost + fuel_cost * 2

    def ride_to(self, location: list[int], fuel_price: float) -> None:
        distance = self.calculate_distance(location)
        trip_cost = self.car.calculate_fuel_cost(distance, fuel_price)

        self.money -= trip_cost
        self.location = location

    def buy_products(self, shop: Shop) -> None:
        products_cost = shop.calculate_products_cost(self.product_cart)
        self.money -= products_cost
