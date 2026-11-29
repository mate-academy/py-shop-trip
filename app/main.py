import json
from app.customer import Customer
from app.shop import Shop
from pathlib import Path


def shop_trip() -> None:
    config_path = Path(__file__).resolve().parent / "config.json"
    with open(config_path, "r") as file:
        config = json.load(file)
    fuel_price = config["FUEL_PRICE"]
    customers_config = config["customers"]
    shops_config = config["shops"]

    customers = [Customer(**customer) for customer in customers_config]
    shops = [Shop(**shop) for shop in shops_config]

    for index, customer in enumerate(customers):
        customer.print_info(shops, fuel_price)
        if index < len(customers) - 1:
            print()
