from __future__ import annotations
from math import dist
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
        distance = dist(shop.location, customer.location)
        distance_price = (distance * 2) * fuel * self.fuel_consumption / 100
        return round(distance_price, 2)
