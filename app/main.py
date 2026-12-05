import json
import pathlib
from app.car import Car
from app.customer import Customer
from app.shop import Shop


def shop_trip() -> None:
    file_json = pathlib.Path(__file__).resolve().parent / "config.json"
    with open(file_json, encoding="utf-8") as config_file:
        config = json.load(config_file)
        shops_list = []
        for shop in config["shops"]:
            shops_list.append(Shop(
                name=shop["name"],
                location=shop["location"],
                products=shop["products"],
            ))
        customer_list = []
        fuel_price = config["FUEL_PRICE"]
        for customer in config["customers"]:
            car_data = customer["car"]
            car = Car(
                brand=car_data["brand"],
                fuel_consumption=car_data["fuel_consumption"],
                fuel_price=fuel_price,
            )
            customer_list.append(Customer(
                name=customer["name"],
                product_cart=customer["product_cart"],
                location=customer["location"],
                money=customer["money"],
                car=car,
            ))
        for customer_obj in customer_list:
            print(customer_obj.how_much_money())
            cheapest_shop = None
            min_trip_cost = None
            for shop_obj in shops_list:
                trip_cost = customer_obj.trip_calculation(shop_obj)
                print(customer_obj.list_of_stores(shop_obj))
                if min_trip_cost is None or trip_cost < min_trip_cost:
                    min_trip_cost = trip_cost
                    cheapest_shop = shop_obj

            if cheapest_shop is None or min_trip_cost is None:
                continue

            if not customer_obj.option_to_pay_for_the_trip(cheapest_shop):
                print(
                    f"{customer_obj.name} doesn't have enough "
                    f"money to make a purchase in any shop"
                )
                continue

            print(customer_obj.rides_to_shop(cheapest_shop))
            print()
            customer_obj.pay_for_the_trip(cheapest_shop)
            print()
            print(customer_obj.rides_to_home())
            print(customer_obj.remaining_money())
            print()
