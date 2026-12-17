from dataclasses import dataclass
from app.car import Car
from app.calculate_distance import calculate_distance


@dataclass
class Customer:
    name: str
    product_cart: dict
    location: list
    money: int
    car: Car

    def __post_init__(self) -> None:
        self.home_location = self.location.copy()

    def calculate_fuel_cost(self, shop_location: list,
                            fuel_price: float | int) -> float | int:
        distance = calculate_distance(self.location, shop_location)
        return (distance / 100) * fuel_price * self.car.fuel_consumption * 2

    def enough_money(self, total_cost: float | int) -> bool:
        return self.money >= total_cost

    def go_to_shop(self, shop_location: list) -> None:
        self.location = shop_location

    def return_home(self) -> None:
        self.location = self.home_location

    def money_left(self, total_cost: float | int) -> float | int:
        self.money -= total_cost
        return self.money
