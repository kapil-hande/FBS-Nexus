# class product 
class Product:
    Discount = 10 #10%

    def __init__(self,pid=0,pname="unknown",price=0,quantity=0):
        self.pid = pid 
        self.pname = pname 
        self.price = price 
        self.quantity = quantity

    def applyDiscount(self):
        dis_price = self.price - (self.price * Product.Discount / 100) 
        return dis_price

    def showProduct(self):
        print("\nProduct ID: ",self.pid)
        print("product name: ",self.pname) 
        print("Product Price",self.price)
        print("Product Quantity: ",self.quantity)
        print("discounted price: ",self.applyDiscount()) 

    def __del__(self):
        print("product object destroyed")

# object 
p1 = Product(1,"laptop",50000,2)
p1.showProduct()          