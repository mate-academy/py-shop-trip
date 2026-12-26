import json
import math

from app.customer import Customer
from app.shop import Shop


def shop_trip() -> None:
    with open("app/config.json", encoding="utf-8") as file:
        config = json.load(file)
    customers = [Customer(**data) for data in config["customers"]]
    shops = [Shop(**data) for data in config["shops"]]
    fuel_price = config["FUEL_PRICE"]
    for customer in customers:
        best_shop = None
        best_total = None
        best_products = 0
        best_fuel = 0
        for shop in shops:
            if not all(
                product in shop.products
                for product in customer.product_cart
            ):
                continue
            products = sum(
                shop.products[product] * quantity
                for product, quantity in customer.product_cart.items()
            )
            distance = math.dist(customer.location, shop.location)
            fuel = round(2 * distance * fuel_price, 2)
            total = round(products + fuel, 2)
            if best_total is None or total < best_total:
                best_shop = shop
                best_total = total
                best_products = products
                best_fuel = fuel
        print(f"{customer.name} has {customer.money} dollars")
        if best_shop is None or best_total > customer.money:
            print(
                f"{customer.name} doesn't have enough money "
                "to make purchase in any shop"
            )
            continue
        print(
            f"{customer.name}'s trip to the {best_shop.name} "
            f"costs {best_total} dollars"
        )
        for product, quantity in customer.product_cart.items():
            price = best_shop.products[product]
            print(
                f"{quantity} {product}s for {price} dollars"
            )
        print(f"Fuel cost: {best_fuel} dollars")
        print(
            f"{customer.name} rides home\n"
            f"{customer.name} now has "
            f"{round(customer.money - best_total, 2)} dollars\n"
        )
