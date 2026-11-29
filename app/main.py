import json
from app.customer import Customer
from app.shop import Shop
from app.car import Car
from pathlib import Path


def shop_trip() -> None:
    config_path = Path(__file__).resolve().parent / "config.json"
    with open(config_path, "r") as file:
        config = json.load(file)
    fuel_price = config["FUEL_PRICE"]
    customers_config = config["customers"]
    shops_config = config["shops"]

    customers = []
    for customer in customers_config:
        customer = Customer(
            customer["name"],
            customer["product_cart"],
            customer["location"],
            customer["money"],
            Car(customer["car"])
        )
        customers.append(customer)

    shops = []
    for shop in shops_config:
        shop = Shop(
            shop["name"],
            shop["location"],
            shop["products"]
        )
        shops.append(shop)

    for index, customer in enumerate(customers):
        customer.print_info(shops, fuel_price)
        if index < len(customers) - 1:
            print()
