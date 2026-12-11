import json

from app.customer import Customer


def shop_trip() -> None:
    with open("app/config.json") as file:
        data = json.load(file)
    customers_data = data["customers"]
    shops_data = data["shops"]
    for index, customer in enumerate(customers_data):
        customer = Customer(customer)
        print(f"{customer.name} has {customer.money:g} dollars")
        result = customer.pick_shops(shops_data, data["FUEL_PRICE"])
        if result is None:
            continue
        else:
            (best_shop_price, best_shop) = result
            print()
            old_location = customer.location
            customer.location = best_shop.location
            price_for_products = best_shop.calculate_basket(
                customer.product_cart)
            best_shop.print_receipt(
                customer.product_cart,
                price_for_products,
                customer.name
            )
            customer.money -= best_shop_price
            print()
            print(f"{customer.name} rides home")
            customer.location = old_location
            print(
                f"{customer.name} now has {round(customer.money, 2):g} dollars"
            )
            if index < len(customers_data) - 1:
                print()
