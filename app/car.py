from __future__ import annotations
from math import sqrt
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from app.customer import Customer
    from app.shop import Shop


class Car:
    def __init__(self, car: dict) -> None:
        self.brand = car["brand"]
        self.fuel_consumption = car["fuel_consumption"]

    def calc_distance_price(
            self,
            customer: Customer,
            shop: Shop,
            fuel: float
    ) -> float:
        first_coordinate = shop.location[0] - customer.location[0]
        second_coordinate = shop.location[1] - customer.location[1]
        distance_coords = [first_coordinate, second_coordinate]
        distance = sqrt(distance_coords[0] ** 2 + distance_coords[1] ** 2)
        distance_price = (distance * 2) * fuel * self.fuel_consumption / 100
        return round(distance_price, 2)
