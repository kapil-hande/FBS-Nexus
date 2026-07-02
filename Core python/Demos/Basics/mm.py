from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    # def __init__(self, radius):
    #     self.radius = radius

    def area(self, radius):
        return 3.14 * radius ** 2

c1 = Circle()
print("Area of Circle:", c1.area(5))



