# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

# Child class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Inheriting from Device
        self.storage = storage
        self.battery = battery

    def call(self, number):
        return f"📞 Calling {number} from {self.info()}..."

    def charge(self):
        return f"🔋 Charging {self.model}... Battery: {self.battery}%"

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 85)
phone2 = Smartphone("Apple", "iPhone 14", "128GB", 65)

print(phone1.call("123-456-789"))
print(phone2.charge())
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")

class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"

class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"

class Boat(Vehicle):
    def move(self):
        return "🚤 Sailing on water"

# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
