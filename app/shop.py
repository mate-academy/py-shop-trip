from datetime import datetime


class Shop:
    def __init__(
            self,
            name: str,
            location: list[int],
            products: dict[str, float | int]
    ) -> None:
        self.name = name
        self.location = location
        self.products = products

    def calculate_products_cost(
            self,
            product_cart: dict[str, int]
    ) -> float | int:
        total = 0

        for product, quantity in product_cart.items():
            total += self.products[product] * quantity

        return total

    def print_receipt(self, name: str, product_cart: dict[str, int]) -> None:
        date = datetime.today().strftime("%d/%m/%Y %H:%M:%S")
        total = self.calculate_products_cost(product_cart)

        print(
            f"Date: {date}\n"
            f"Thanks, {name}, for your purchase!\n"
            f"You have bought:"
        )

        for product, quantity in product_cart.items():
            print(
                f"{quantity} {product}s for "
                f"{round(quantity * self.products[product], 2)} dollars"
            )

        print(
            f"Total cost is {round(total, 2)} dollars\n"
            f"See you again!"
        )
