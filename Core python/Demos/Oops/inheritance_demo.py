class Vehicle:
    def __init__(self,brand, color, price):
        self.brand = brand 
        self.color = color 
        self.price = price 

    def getData(self):
        return f"BRAND: {self.brand}\nCOLOR: {self.color}\nPRICE: {self.price}"    
    
class car(Vehicle):
    def __init__(self,brand, color, price, sunroof):
        super().__init__(brand, color, price)
        self.sunroof = sunroof

    def getData(self):
        data = super().getData()
        data += f"SUNROOF: {self.sunroof}"
        return data 
    
c1 = car ("BMW","BLACK",2000000,"yes")    
print(c1.getData())        

