import math

from app.car import Car
from app.shop import Shop


class Customer:
    def __init__(self, customer_data: dict) -> None:
        self.name = customer_data["name"]
        self.product_cart = customer_data["product_cart"]
        self.location = customer_data["location"]
        self.money = customer_data["money"]
        self.car = customer_data["car"]

    def pick_shops(self, shops: dict, fuel_price: int) -> tuple | None:
        cheapest_shop = None
        car = Car(self.car)
        for shop in shops:
            shop = Shop(shop)
            distance = math.dist(self.location, shop.location)
            total_price = (shop.calculate_basket(self.product_cart)
                           + car.calculate_fuel_cost(distance, fuel_price) * 2)
            total_price = round(total_price, 2)
            print(f"{self.name}'s trip to the {shop.name} costs"
                  f" {total_price:.2f}")
            if cheapest_shop is None:
                cheapest_shop = (total_price, shop)
            elif cheapest_shop[0] > total_price:
                cheapest_shop = (total_price, shop)
        if cheapest_shop[0] <= self.money:
            print(f"{self.name} rides to {cheapest_shop[1].name}")
            self.location = cheapest_shop[1].location
            return cheapest_shop
        else:
            print(f"{self.name} doesn't have enough money"
                  f" to make a purchase in any shop")
            return None
