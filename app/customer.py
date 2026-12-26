class Customer:
    def __init__(
        self,
        name: str,
        product_cart: dict[str, int],
        location: list[int],
        money: int,
    ) -> None:
        self.name = name
        self.product_cart = product_cart
        self.location = location
        self.money = money
