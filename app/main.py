from app.read_data import read_data
from app.shop_selector import shop_selector


def shop_trip() -> None:

    customers, shops, fuel_price = read_data("app/config.json")

    for customer in customers:

        print(f"{customer.name} has {customer.money} dollars")

        for shop in shops:
            products_cost = shop.calculate_product_cost(customer.product_cart)
            fuel_cost = customer.calculate_fuel_cost(shop.location, fuel_price)
            total_cost = products_cost + fuel_cost
            print(f"{customer.name}'s trip to the {shop.name} costs "
                  f"{round(total_cost, 2)}")

        selected_shop, total_cost = shop_selector(customer, shops, fuel_price)

        if customer.enough_money(total_cost):
            customer.go_to_shop(selected_shop.location)
            print(f"{customer.name} rides to {selected_shop.name}")
            print()
            selected_shop.get_receipt(customer)
            print()
            customer.return_home()
            print(f"{customer.name} rides home")

            money_left = round(customer.money_left(total_cost), 2)

            print(f"{customer.name} now has {money_left} dollars")
            print()

        else:
            print(f"{customer.name} doesn't have enough money "
                  f"to make a purchase in any shop")
