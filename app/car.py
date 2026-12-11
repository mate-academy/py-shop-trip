class Car:
    def __init__(self, car_data: dict) -> None:
        self.brand = car_data["brand"]
        self.fuel_consumption = car_data["fuel_consumption"]

    def calculate_fuel_cost(self, distance: int, fuel_price: int) -> float:
        total_fuel_cost = (((distance * self.fuel_consumption)
                            / 100 * fuel_price) * 2)
        return total_fuel_cost
