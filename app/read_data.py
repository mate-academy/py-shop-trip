import json
from app.customer import Customer
from app.car import Car
from app.shop import Shop


def read_data(file_path: str) -> tuple:
    with open(file_path, "r") as file:
        data = json.load(file)

    customers = []
    customers_dict = data["customers"]

    for customer in customers_dict:
        car = Car(customer["car"]["brand"],
                  customer["car"]["fuel_consumption"])
        cust = Customer(
            customer["name"],
            customer["product_cart"],
            customer["location"],
            customer["money"],
            car)

        customers.append(cust)

    shops = []
    shops_dict = data["shops"]

    for shop in shops_dict:
        shop_obj = Shop(shop["name"], shop["location"], shop["products"])
        shops.append(shop_obj)

    fuel_price = data["FUEL_PRICE"]

    return customers, shops, fuel_price
