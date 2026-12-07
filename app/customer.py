from math import dist

from app.shop import Shop, format_money


class Customer:
    def __init__(
        self,
        name: str,
        product_cart: dict[str, int],
        location: list[int],
        money: float,
        car: dict,
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.location = location
        self.money = money
        self.fuel_consumption = car["fuel_consumption"]

    def travel_cost(self, shop: Shop, fuel_price: float) -> float:
        distance = dist(self.location, shop.location)
        return distance * self.fuel_consumption / 100 * fuel_price

    def shop(self, shops: list[Shop], fuel_price: float) -> None:
        print(f"{self.name} has {format_money(self.money)} dollars")
        cheapest_shop = None
        cheapest_cost = float("inf")
        for shop in shops:
            cost = (
                shop.cart_cost(self.product_cart)
                + 2 * self.travel_cost(shop, fuel_price)
            )
            print(
                f"{self.name}'s trip to the {shop.name} "
                f"costs {format_money(cost)}"
            )
            if cost < cheapest_cost:
                cheapest_shop = shop
                cheapest_cost = cost

        if cheapest_shop is None or cheapest_cost > self.money:
            print(
                f"{self.name} doesn't have enough money "
                "to make a purchase in any shop"
            )
            return

        home = self.location
        print(f"{self.name} rides to {cheapest_shop.name}")
        self.location = cheapest_shop.location
        cheapest_shop.print_receipt(self.name, self.product_cart)
        print(f"{self.name} rides home")
        self.location = home
        self.money -= cheapest_cost
        print(f"{self.name} now has {format_money(self.money)} dollars")
