import datetime


class Shop:
    def __init__(self, shop_data: dict) -> None:
        self.name = shop_data["name"]
        self.location = shop_data["location"]
        self.products = shop_data["products"]

    @staticmethod
    def _format_price(price: float) -> int | float:
        """example: 1.0 -> 1"""
        price = round(price, 2)

        return int(price) if (isinstance(price, float)
                              and price.is_integer()) else price

    def products_cost(self, cart: dict[str, int]) -> float:
        return sum(
            self.products[product] * quantity
            for product, quantity in cart.items()
        )

    def receipt(self, cart: dict[str, int], customer_name: str) -> str:
        result = []
        result.append(
            f"Date: {datetime.datetime.now():%d/%m/%Y %H:%M:%S}"
        )
        result.append(f"Thanks, {customer_name}, for your purchase!")
        result.append("You have bought:")
        for product, quantity in cart.items():
            price = self._format_price(quantity * self.products[product])
            result.append(
                f"{quantity} {product}s for {price} dollars"
            )
        total_price = self._format_price(self.products_cost(cart))
        result.append(f"Total cost is {total_price} dollars")
        result.append("See you again!")

        return "\n".join(result)
