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
            name=customer["name"],
            product_cart=customer["product_cart"],
            location=customer["location"],
            money=customer["money"],
            car=Car(
                brand=customer["car"]["brand"],
                fuel_consumption=customer["car"]["fuel_consumption"],
            ),
        )
        for customer in config["customers"]
    ]
    shops = [
        Shop(
            name=shop["name"],
            location=shop["location"],
            products=shop["products"],
        )
        for shop in config["shops"]
    ]
    for index, customer in enumerate(customers):
        if index:
            print()
        print(f"{customer.name} has {customer.money} dollars")
        home_location = customer.location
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
                / 100 * config["FUEL_PRICE"],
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
        if customer.money < best_total:
            print(
                f"{customer.name} doesn't have enough money "
                "to make a purchase in any shop"
            )
            continue
        print(f"{customer.name} rides to {best_shop.name}")
        print()
        customer.location = best_shop.location
        best_shop.print_receipt(customer)
        print()
        customer.location = home_location
        customer.money -= best_total
        print(f"{customer.name} rides home")
        print(
            f"{customer.name} now has "
            f"{round(customer.money, 2)} dollars"
        )
