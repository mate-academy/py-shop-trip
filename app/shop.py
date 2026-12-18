import datetime


def format_money(amount: float) -> str:
    amount = round(amount, 2)
    if amount == int(amount):
        return str(int(amount))
    return str(amount)


class Shop:
    def __init__(
            self,
            name: str,
            location: list[float],
            products: dict[str, float]
    ) -> None:
        self.name = name
        self.location = location
        self.products = products

    def products_cost(self, product_cart: dict[str, int]) -> float:
        return sum(
            self.products[product] * amount
            for product, amount in product_cart.items()
        )

    def print_receipt(
            self,
            customer_name: str,
            product_cart: dict[str, int]
    ) -> None:
        purchase_time = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(f"Date: {purchase_time}")
        print(f"Thanks, {customer_name}, for your purchase!")
        print("You have bought:")
        for product, amount in product_cart.items():
            product_cost = self.products[product] * amount
            print(
                f"{amount} {product}s for "
                f"{format_money(product_cost)} dollars"
            )
        total_cost = format_money(self.products_cost(product_cart))
        print(f"Total cost is {total_cost} dollars")
        print("See you again!\n")
