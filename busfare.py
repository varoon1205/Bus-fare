class Vehicle:
    def __init__(self, name, seating_capacity):
        self.name = name
        self.seating_capacity = seating_capacity
    def fare(self):
        return self.seating_capacity * 100
    
class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        maintenence_charge = base_fare * 0.10
        return base_fare + maintenence_charge
my_bus = Bus("Express City Bus", 50)
print(f"Bus Name: {my_bus.name}")
print(f"Final Fare: ${my_bus.fare()}")