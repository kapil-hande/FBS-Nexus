# product class 
class Product:
    def __init__(self,pid=0,pname=" ",price=0.0,quantity=0):
        self.pid = pid 
        self.pname = pname 
        self.price = price 
        self.quantity = quantity

    def showproduct(self):
        print("\nproduct Details")
        print("product id: ",self.pid)
        print("product name: ",self.pname)
        print("product price: ",self.price) 
        print("product quantity: ",self.quantity)   

    def __del__(self):
        print("Product Object Destroyed")

# parameterless constructor 
p1 = Product()
p1.showproduct()
print("#############################")
# parameterized constructor 
p2 = Product(201,"laptop",45000,10)
p2.showproduct()