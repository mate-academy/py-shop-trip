import math


class Car:
    def __init__(
        self,
        brand: str,
        fuel_consumption: float
    ) -> None:
        self.brand = brand
        self.fuel_consumption = fuel_consumption

    def calculate_fuel_cost(
        self,
        start_location: list,
        end_location: list,
        fuel_price: float
    ) -> float:
        distance = math.dist(start_location, end_location)

        return (
            distance
            * self.fuel_consumption
            / 100
            * fuel_price
        )
