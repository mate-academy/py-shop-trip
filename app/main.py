def shop_trip() -> None:
    import json

    from app.car import Car
    from app.customer import Customer
    from app.shop import Shop

    with open("app/config.json", "r") as file:
        config = json.load(file)

    fuel_price = config["FUEL_PRICE"]

    shops = [
        Shop(
            name=shop["name"],
            location=shop["location"],
            products=shop["products"],
        )
        for shop in config["shops"]
    ]

    for customer_data in config["customers"]:
        car = Car(
            brand=customer_data["car"]["brand"],
            fuel_consumption=customer_data["car"]["fuel_consumption"],
        )

        customer = Customer(
            name=customer_data["name"],
            product_cart=customer_data["product_cart"],
            location=customer_data["location"],
            money=customer_data["money"],
            car=car,
        )

        print(f"{customer.name} has {customer.money:g} dollars")

        trips = []

        for shop in shops:
            trip_cost = customer.calculate_trip_cost(
                shop,
                fuel_price,
            )

            trips.append((trip_cost, shop))

            print(
                f"{customer.name}'s trip to the {shop.name} "
                f"costs {trip_cost:.2f}"
            )

        cheapest_cost, cheapest_shop = min(
            trips,
            key=lambda trip: trip[0],
        )

        if cheapest_cost > customer.money:
            print(
                f"{customer.name} doesn't have enough money "
                f"to make a purchase in any shop"
            )
            continue

        print(
            f"{customer.name} rides to "
            f"{cheapest_shop.name}"
        )

        customer.location = cheapest_shop.location.copy()

        print()

        cheapest_shop.print_receipt(
            customer.name,
            customer.product_cart,
        )

        print()

        customer.money -= cheapest_cost

        print(f"{customer.name} rides home")

        customer.location = customer.home_location.copy()

        print(
            f"{customer.name} now has "
            f"{customer.money:.2f} dollars"
        )

        print()
