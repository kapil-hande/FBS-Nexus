###Multiple Inheritance
# A class inherits from a class, which itself inherits from another class.

class Vehicle:
    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class SportsCar(Car):
    def speed(self):
        print("Sports car is fast")

obj = SportsCar()
obj.start()
obj.drive()
obj.speed()
