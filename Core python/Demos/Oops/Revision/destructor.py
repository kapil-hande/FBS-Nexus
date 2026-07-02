class Car:
    def __init__(self, brand, color, price):
        self.brand = brand 
        self.color = color
        self.price = price 

    def getData(self):
        data = f"BRAND : {self.brand}\n COLOR : {self.color}\n PRICE : {self.price}"
        return data 

    def __del__(self):
        print("Destructor called.") 

c1 = Car("Toyota", "Black",5000000)
print(c1.getData()) 

# del c1
print("############################")

c2= Car("BMW","black",2000000)
print(c2.getData())

print(c1.brand)