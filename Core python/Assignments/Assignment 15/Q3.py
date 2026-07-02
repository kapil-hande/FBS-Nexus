# shirt class 
class Shirt:
    def __init__(self,sid=0,sname=" ",stype=" ",price=0.0,size=" "):
        self.sid = sid 
        self.sname = sname 
        self.stype = stype
        self.price = price 
        self.size = size

    def showshirt(self):
        print("\nShirt Details")
        print("shirt price: ",self.price)
        print("shirt size: ",self.size)
        print("shirt type: ",self.stype)    
        print("shirt name: ",self.sname)
        print("shirt id: ",self.sid)

    def __del__(self):
        print("shirt object Destroyed")

# parameterless constructor 
s1 = Shirt()
s1.showshirt()
print("----------------------------")
# parameterized constructor 
s2 = Shirt(123,"short kudta","cotton",1200,"M")
s2.showshirt()