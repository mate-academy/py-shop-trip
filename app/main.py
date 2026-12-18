import json

from pathlib import Path

from app.shop import Shop
from app.car import Car
from app.customer import Customer


def shop_trip() -> None:
    config_path = Path(__file__).parent / "config.json"
    # open config file to read all values
    with open(config_path) as config_file:
        config = json.load(config_file)

    # get all values from config file
    fuel_price = config["FUEL_PRICE"]
    customers = config["customers"]
    shops = config["shops"]

    # get all shops from config file
    all_shops = []

    for shop in shops:
        all_shops.append(Shop(**shop))

    # get all customers from config file
    all_customers = []

    for customer in customers:
        car = Car(**customer["car"])
        customer["car"] = car
        all_customers.append(Customer(**customer))

    # calculate trip prices
    for customer in all_customers:
        name = customer.name
        money = customer.money
        home_location = customer.location
        shop_prices = {}
        print(f"{name} has {money} dollars")

        for shop in all_shops:
            shop_name = shop.name
            trip_cost = customer.calculate_trip_cost(fuel_price, shop)
            shop_prices[shop] = trip_cost

            print(
                f"{name}'s trip to the {shop_name} costs {round(trip_cost, 2)}"
            )

        cheapest_shop = min(shop_prices, key=shop_prices.get)
        cheapest_cost = shop_prices[cheapest_shop]

        if cheapest_cost <= money:
            print(f"{name} rides to {cheapest_shop.name}\n")
            customer.ride_to(cheapest_shop.location, fuel_price)
            customer.buy_products(cheapest_shop)
            cheapest_shop.print_receipt(name, customer.product_cart)

            customer.ride_to(home_location, fuel_price)
            print(
                f"\n"
                f"{name} rides home\n"
                f"{name} now has {round(customer.money, 2)} dollars\n"
            )
        else:
            print(
                f"{name} doesn't have enough money "
                f"to make a purchase in any shop"
            )
