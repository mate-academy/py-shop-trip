import datetime


class Shop:
    def __init__(
        self,
        name: str,
        location: list,
        products: dict
    ) -> None:
        self.name = name
        self.location = location
        self.products = products

    def calculate_products_cost(
        self,
        product_cart: dict
    ) -> float:
        return sum(
            self.products[product] * amount
            for product, amount in product_cart.items()
        )

    def print_receipt(
        self,
        customer_name: str,
        product_cart: dict
    ) -> None:
        print(
            "Date: "
            f"{datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
        )
        print(f"Thanks, {customer_name}, for your purchase!")
        print("You have bought:")

        total = 0.0

        for product, amount in product_cart.items():
            cost = round(
                self.products[product] * amount,
                2
            )
            total += cost

            print(
                f"{amount} {product}s for "
                f"{cost:g} dollars"
            )

        total = round(total, 2)

        print(f"Total cost is {total:g} dollars")
        print("See you again!")
