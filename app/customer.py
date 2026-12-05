import math
from app.car import Car
from app.shop import Shop


class Customer:

    def __init__(
            self,
            name: str,
            product_cart: dict[str, int],
            money: int | float,
            car: Car,
            location: list[int]
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.money = round(money, 2)
        self.car = car
        self.location = location

    def how_much_money(self) -> str:
        return f"{self.name} has {self.money} dollars"

    def trip_calculation(
            self,
            shop: Shop
    ) -> float:
        distance = (math.dist(self.location, shop.location)) * 2
        cost_of_the_trip = (self.car.cost_of_the_trip(distance)
                            + shop.cost_of_the_basket(self.product_cart))
        return round(cost_of_the_trip, 2)

    def list_of_stores(
            self,
            shop: Shop
    ) -> str:
        name_s = f"{self.name}'s"
        return (f"{name_s} trip to the "
                f"{shop.name} costs "
                f"{self.trip_calculation(shop)}")

    def option_to_pay_for_the_trip(
            self,
            shop: Shop
    ) -> bool:
        if self.money >= self.trip_calculation(shop):
            return True
        return False

    def pay_for_the_trip(
            self,
            shop: Shop
    ) -> None:
        if self.option_to_pay_for_the_trip(shop):
            trip_cost = self.trip_calculation(shop)
            home_location = self.location
            self.location = shop.location
            self.money = round(self.money - trip_cost, 2)
            print(shop.get_receipt(self.name, self.product_cart))
            self.location = home_location

    def rides_to_shop(
            self,
            shop: Shop
    ) -> str:
        return f"{self.name} rides to {shop.name}"

    def rides_to_home(self) -> str:
        return f"{self.name} rides home"

    def remaining_money(self) -> str:
        return f"{self.name} now has {self.money} dollars"
