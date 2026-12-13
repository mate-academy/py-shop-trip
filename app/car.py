class Car:
    def __init__(self, brand: str, fuel_consumption: float) -> None:
        self.brand = brand
        self.fuel_consumption = fuel_consumption

    def calculate_fuel_cost(
            self,
            location_from: list[int],
            location_to: list[int],
            fuel_price: float
    ) -> float:
        x_from, y_from = location_from
        x_to, y_to = location_to
        distance = ((x_to - x_from) ** 2 + (y_to - y_from) ** 2) ** 0.5
        return self.fuel_consumption / 100 * distance * fuel_price
