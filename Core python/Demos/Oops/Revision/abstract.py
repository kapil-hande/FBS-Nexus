from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass 
    
class Car(Vehicle):
    def start(self):
        print("car starts with key.")

class Bike(Vehicle):
    def start(self):
        print("Bike starts with self-start button.")

c = Car()
c.start()

c = Bike()
c.start()

