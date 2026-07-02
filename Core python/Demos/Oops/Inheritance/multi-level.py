class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

class Car(Vehicle):
    def __init__(self, make, model, year):
        super().__init__(make, model)
        self.year = year

class Motorcycle(Vehicle):
    def __init__(self, make, model, engine_capacity):
        super().__init__(make, model)
        self.engine_capacity = engine_capacity

obj = Car("Toyota", "Camry", 2020)
print(obj.make, obj.model, obj.year)

motorcycle = Motorcycle("Harley-Davidson", "Street 750", 750)
print(motorcycle.make, motorcycle.model, motorcycle.engine_capacity)
