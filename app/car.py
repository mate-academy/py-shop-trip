class Car:
    def __init__(self, car_data: dict) -> None:
        self.brand = car_data["brand"]
        self.fuel_consumption = car_data["fuel_consumption"]

    def calculate_fuel_cost(self,
                            dist: int | float,
                            fuel_price: int | float
                            ) -> float | int:
        total_fuel_cost = ((dist * self.fuel_consumption) / 100 * fuel_price)
        return total_fuel_cost
