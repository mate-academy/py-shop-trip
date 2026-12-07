import json
from pathlib import Path

from app.customer import Customer
from app.shop import Shop


def shop_trip() -> None:
    config_path = Path(__file__).with_name("config.json")
    with config_path.open(encoding="utf-8") as file:
        config = json.load(file)

    shops = [Shop(**shop_data) for shop_data in config["shops"]]
    for index, customer_data in enumerate(config["customers"]):
        if index:
            print()
        Customer(**customer_data).shop(shops, config["FUEL_PRICE"])
