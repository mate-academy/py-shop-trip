class Car:

    def __init__(
            self,
            brand: str,
            fuel_consumption: float,
            fuel_price: float
    ) -> None:
        self.brand = brand
        self.fuel_consumption = fuel_consumption
        self.fuel_price = fuel_price

    def cost_of_the_trip(self, distance: float) -> float:
        consumption = (self.fuel_consumption / 100) * distance
        fuel_cost = consumption * self.fuel_price
        return fuel_cost
