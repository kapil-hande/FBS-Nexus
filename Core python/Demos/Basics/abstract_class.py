from abc import ABC , abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass 

class Circle(Shape):
    def area(self,radius):
        return 3.14 * radius * radius 

c1 = Circle()
result = c1.area(5)        
print(result)