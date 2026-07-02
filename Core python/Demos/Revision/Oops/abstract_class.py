from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass 

    @abstractmethod
    def stop(self):
        pass 

class Car(Vehicle):
    def start(self):
        print("Car is started..!") 

    def stop(self):
        print("Car is stopped!")       

c1 = Car()
c1.start()
c1.stop()