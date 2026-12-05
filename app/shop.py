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

    def cost_of_the_basket(self, product_cart: dict[str, int]) -> float:
        basket_cost = 0.0
        for product, quantity in product_cart.items():
            if product in self.products:
                basket_cost += self.products[product] * quantity
        return basket_cost

    def get_receipt(
            self,
            customer_name: str,
            product_cart: dict[str, int],
            date_of_purchase: datetime.datetime | None = None,
    ) -> str:
        current_date = date_of_purchase or datetime.datetime.now()
        current_date = current_date.strftime("%d/%m/%Y %H:%M:%S")
        total_cost = round(self.cost_of_the_basket(product_cart), 2)
        bought: list[str] = []
        for product, quantity in product_cart.items():
            if product in self.products:
                if quantity > 1:
                    product_name = f"{product}s"
                else:
                    product_name = product
                item_cost = round(self.products[product] * quantity, 2)
                formatted_cost = (
                    int(item_cost) if item_cost.is_integer() else item_cost
                )
                bought.append(
                    f"{quantity} {product_name} for {formatted_cost} dollars"
                )
        total_list = f"Total cost is {total_cost} dollars"
        see_you_again = "See you again!"
        receipt_lines = [
            f"Date: {current_date}",
            f"Thanks, {customer_name}, for your purchase!",
            "You have bought:"
        ]
        receipt_lines.extend(bought)
        receipt_lines.extend([total_list, see_you_again])
        return "\n".join(receipt_lines)
