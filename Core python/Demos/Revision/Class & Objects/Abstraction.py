from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.radius = r

    def area(self):
        print("Area of Circle =", 3.14 * self.radius * self.radius)

obj = Circle(5)
obj.area()