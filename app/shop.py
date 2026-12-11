import datetime


class Shop:
    def __init__(self, shops_data: dict) -> None:
        self.name = shops_data["name"]
        self.location = shops_data["location"]
        self.products = shops_data["products"]

    def calculate_basket(self, basket: dict) -> float | int:
        total_price = 0
        for key, value in basket.items():
            if key in self.products:
                price_for_product = self.products[key] * value
                total_price += price_for_product
            else:
                raise KeyError("Product not found in basket")
        return total_price

    def print_receipt(self,
                      basket: dict,
                      total_price: float,
                      customer_name: str
                      ) -> None :
        print(f"Date: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"Thanks, {customer_name}, for your purchase!")
        print("You have bought:")
        for key, value in basket.items():
            price_for_product = self.products[key] * value
            print(f"{value} {key}s for {round(price_for_product, 2):g} dollars")
        print(f"Total cost is {round(total_price, 2):g} dollars")
        print("See you again!")
