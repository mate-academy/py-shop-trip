from datetime import datetime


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
            f"Date: "
            f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
        )
        print(f"Thanks, {customer_name}, for your purchase!")
        print("You have bought:")

        total = 0.0

        for product, amount in product_cart.items():
            cost = self.products[product] * amount
            total += cost

            print(
                f"{amount} {product}s for "
                f"{cost:g} dollars"
            )

        print(f"Total cost is {total:g} dollars")
        print("See you again!")
