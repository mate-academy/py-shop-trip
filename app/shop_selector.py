from app.customer import Customer


def shop_selector(customer: Customer, shops: list, fuel_price: float) -> tuple:

    shops_expenses = []

    for shop in shops:
        total_cost = (customer.calculate_fuel_cost(shop.location, fuel_price)
                      + shop.calculate_product_cost(customer.product_cart))

        shops_expenses.append((shop, total_cost))

    cheapest_option = min(shops_expenses, key=lambda shop: shop[1])

    return cheapest_option
