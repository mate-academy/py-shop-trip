from dataclasses import dataclass
from app.car import Car


@dataclass
class Customer:
    name: str
    product_cart: dict
    location: list[int]
    money: int
    car: dict

    def __post_init__(self) -> None:
        self.car = Car(self.car)

    def print_info(self, shops: list, fuel_price: float) -> None:
        print(f"{self.name} has {self.money} dollars")
        cheapest_cost = 0
        cheapest_shop = None
        home_location = self.location
        for shop in shops:
            check_sum = shop.calc_products_cost(self)
            car = self.car
            distance_cost = car.calc_distance_price(self, shop, fuel_price)
            trip_cost = distance_cost + check_sum
            print(
                f"{self.name}'s trip to the {shop.name} costs {trip_cost:.2f}"
            )
            if cheapest_cost > trip_cost or cheapest_cost == 0:
                cheapest_cost = trip_cost
                cheapest_shop = shop

        if self.money >= cheapest_cost and cheapest_shop is not None:
            self.money -= cheapest_cost
            print(f"{self.name} rides to {cheapest_shop.name}")
            self.location = cheapest_shop.location
            cheapest_shop.print_check(self)
            print(
                f"{self.name} rides home\n"
                f"{self.name} now has {self.money:.2f} dollars"
            )
            self.location = home_location
        else:
            print(
                f"{self.name} doesn't have enough money "
                f"to make a purchase in any shop"
            )
