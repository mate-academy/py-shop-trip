import datetime


def format_money(amount: float) -> str:
    return f"{amount:.2f}".rstrip("0").rstrip(".")


class Shop:
    def __init__(
        self, name: str, location: list[int], products: dict[str, float]
    ) -> None:
        self.name = name
        self.location = location
        self.products = products

    def cart_cost(self, cart: dict[str, int]) -> float:
        return sum(self.products[product] * quantity
                   for product, quantity in cart.items())

    def print_receipt(self, customer_name: str, cart: dict[str, int]) -> None:
        now = datetime.datetime.now()
        print(f"\nDate: {now:%d/%m/%Y %H:%M:%S}")
        print(f"Thanks, {customer_name}, for your purchase!")
        print("You have bought:")
        for product, quantity in cart.items():
            cost = format_money(self.products[product] * quantity)
            print(f"{quantity} {product}s for {cost} dollars")
        print(f"Total cost is {format_money(self.cart_cost(cart))} dollars")
        print("See you again!\n")
