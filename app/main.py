import json
from pathlib import Path

from app.customer import Customer
from app.shop import Shop


def shop_trip() -> None:
    config_path = Path("app") / "config.json"
    with open(config_path, "rb") as file:
        data = json.load(file)

    fuel_price = data["FUEL_PRICE"]
    customers = [Customer(customer) for customer in data["customers"]]
    shops = [Shop(shop) for shop in data["shops"]]
    result = []

    for customer in customers:
        car = customer.car
        product_cart = customer.product_cart
        shop_options = {}
        result.append(f"{customer.name} has {customer.money} dollars")
        for shop in shops:
            fuel_cost = car.calculate_fuel_cost(
                customer.location, shop.location, fuel_price
            )
            total_cost = (fuel_cost * 2) + shop.products_cost(product_cart)
            shop_options[shop] = total_cost
            result.append(
                f"{customer.name}'s trip to the "
                f"{shop.name} costs {total_cost:.2f}"
            )
        chosen_shop = min(shop_options, key=shop_options.get)
        total_cost = shop_options[chosen_shop]
        if customer.money >= total_cost:
            customer.riding_to(chosen_shop.location, fuel_price)
            result.append(f"{customer.name} rides to {chosen_shop.name}\n")
            result.append(customer.shopping(chosen_shop))
            result.append(f"\n{customer.name} rides home")
            customer.riding_home(fuel_price)
            result.append(
                f"{customer.name} now has {customer.money:.2f} dollars\n"
            )
        else:
            result.append(
                f"{customer.name} "
                f"doesn't have enough money to make a purchase in any shop\n"
            )
    print("\n".join(result), end="")
