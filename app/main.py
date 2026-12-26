import datetime
import json
import math

from app.car import Car
from app.customer import Customer
from app.shop import Shop


def shop_trip() -> None:
    with open("app/config.json", encoding="utf-8") as file:
        config = json.load(file)
    customers = []
    for data in config["customers"]:
        data = dict(data)
        data["car"] = Car(**data["car"])
        customers.append(Customer(**data))
    shops = [Shop(**data) for data in config["shops"]]
    fuel_price = config["FUEL_PRICE"]
    for customer in customers:
        print(f"{customer.name} has {customer.money} dollars")
        best_shop = None
        best_total = None
        best_fuel = 0
        for shop in shops:
            products = sum(
                shop.products[product] * quantity
                for product, quantity in customer.product_cart.items()
            )
            distance = math.dist(customer.location, shop.location)
            fuel = round(
                2
                * distance
                * customer.car.fuel_consumption
                / 100
                * fuel_price,
                2,
            )
            total = round(products + fuel, 2)
            print(
                f"{customer.name}'s trip to the {shop.name} "
                f"costs {total} dollars"
            )
            if best_total is None or total < best_total:
                best_shop = shop
                best_total = total
                best_fuel = fuel
        if best_shop is None or best_total > customer.money:
            print(
                f"{customer.name} doesn't have enough money "
                "to make purchase in any shop"
            )
            continue
        print(f"{customer.name} rides to {best_shop.name}")
        customer.location = list(best_shop.location)
        print(
            f"Date: "
            f"{datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
        )
        print(
            f"Thanks, {customer.name}, for your purchase!"
        )
        print("You have bought:")
        for product, quantity in customer.product_cart.items():
            price = best_shop.products[product]
            total_price = round(price * quantity, 2)
            print(
                f"{quantity} {product}s for {total_price} dollars"
            )
        print(f"Total cost is {best_total} dollars")
        print("See you again!")
        print(f"{customer.name} rides home")
        customer.money = round(customer.money - best_total, 2)
        print(
            f"{customer.name} now has {customer.money} dollars"
        )
        print()
