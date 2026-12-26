import datetime
import json
import math

from app.car import Car
from app.customer import Customer
from app.shop import Shop


def shop_trip() -> None:
    with open("app/config.json") as config_file:
        config = json.load(config_file)
    customers = [
        Customer(
            name=data["name"],
            product_cart=data["product_cart"],
            location=data["location"],
            money=data["money"],
            car=Car(**data["car"]),
        )
        for data in config["customers"]
    ]
    shops = [Shop(**data) for data in config["shops"]]
    fuel_price = config["FUEL_PRICE"]
    for index, customer in enumerate(customers):
        if index:
            print()
        print(f"{customer.name} has {customer.money} dollars")
        home_location = list(customer.location)
        best_shop = None
        best_total = None
        for shop in shops:
            products_cost = sum(
                shop.products[product] * quantity
                for product, quantity in customer.product_cart.items()
            )
            distance = math.dist(customer.location, shop.location)
            fuel_cost = round(
                2 * distance * customer.car.fuel_consumption
                / 100 * fuel_price,
                2,
            )
            total = round(products_cost + fuel_cost, 2)
            print(
                f"{customer.name}'s trip to the {shop.name} "
                f"costs {total}"
            )
            if best_total is None or total < best_total:
                best_shop = shop
                best_total = total
        if best_shop is None or best_total is None:
            continue
        if customer.money < best_total:
            print(
                f"{customer.name} doesn't have enough money "
                "to make a purchase in any shop"
            )
            continue
        print(f"{customer.name} rides to {best_shop.name}")
        customer.location = list(best_shop.location)
        print(
            "Date: "
            + datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        )
        best_shop.print_receipt(customer)
        print(f"{customer.name} rides home")
        customer.location = home_location
        customer.money = round(customer.money - best_total, 2)
        print(f"{customer.name} now has {customer.money} dollars")
