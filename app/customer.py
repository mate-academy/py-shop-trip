import math

from app.car import Car
from app.shop import Shop


class Customer:
    def __init__(
            self,
            name: str,
            product_cart: dict[str, int],
            location: list[float],
            money: float,
            car: Car
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.location = location
        self.money = money
        self.car = car

    def trip_cost(self, shop: Shop, fuel_price: float) -> float:
        distance = math.dist(self.location, shop.location)
        one_way_fuel_cost = self.car.fuel_cost(distance, fuel_price)
        return (
            one_way_fuel_cost * 2
            + shop.products_cost(self.product_cart)
        )

    def choose_cheapest_shop(
            self,
            shops: list[Shop],
            fuel_price: float
    ) -> tuple[Shop, float]:
        trip_costs = []
        for shop in shops:
            cost = self.trip_cost(shop, fuel_price)
            print(
                f"{self.name}'s trip to the {shop.name} "
                f"costs {round(cost, 2)}"
            )
            trip_costs.append((cost, shop))
        cheapest_cost, cheapest_shop = min(
            trip_costs, key=lambda trip: trip[0]
        )
        return cheapest_shop, cheapest_cost

    def go_shopping(self, shops: list[Shop], fuel_price: float) -> None:
        print(f"{self.name} has {self.money} dollars")
        shop, cost = self.choose_cheapest_shop(shops, fuel_price)

        if cost > self.money:
            print(
                f"{self.name} doesn't have enough money "
                "to make a purchase in any shop"
            )
            return

        home_location = self.location
        print(f"{self.name} rides to {shop.name}\n")
        self.location = shop.location
        shop.print_receipt(self.name, self.product_cart)

        print(f"{self.name} rides home")
        self.location = home_location
        self.money -= cost
        print(f"{self.name} now has {round(self.money, 2)} dollars\n")
