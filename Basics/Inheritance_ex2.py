# Method Overriding with super()
# Extending parent functionality without completely overwriting its constructor.

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def get_info(self):
        return f"{self.brand} {self.model}"

class ElectricCar(Vehicle):
    def __init__(self, brand, model, battery_capacity):
        # Call parent constructor to initialize brand & model
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity

    def get_info(self):
        # Extend parent method
        base_info = super().get_info()
        return f"{base_info} with {self.battery_capacity}kWh battery"

# Usage
tesla = ElectricCar("Tesla", "Model 3", 75)
print(tesla.get_info())  