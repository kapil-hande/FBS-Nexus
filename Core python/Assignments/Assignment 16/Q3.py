# class Shirt 
class Shirt:
    increment = 10

    def __init__(self,sid=0,sname="unknown",stype="formal",price=0,size="small"):
        self.sid = sid 
        self.sname = sname 
        self.stype = stype 
        self.price = price 
        self.size = size 

    def getPrice(self):
        if self.size.lower() == "small":
            return self.price
        elif self.size.lower() == "medium":
            return self.price + (self.price * Shirt.increment / 100)
        elif self.size.lower() == "large":
            return self.price + (self.price * 20 / 100)    
        elif self.size.lower() == "xlarge":
            return self.price + (self.price * 30 / 100)
        else:
            return self.price
        
    def showShirt(self):
        print("\nShirt ID: ",self.sid)
        print("Shirt Name: ",self.sname)
        print("Shirt Type: ",self.stype)
        print("Shirt Size: ",self.size)
        print("Final price: ",self.getPrice())    

    def __del__(self):
        print("Shirt object destroyed")

# object 
s1 = Shirt(1,"peter england","formal",1000,"small")
s2 = Shirt(2,"arrow","formal",1000,"medium")
s3 = Shirt(3,"levis","casual",1000,"large")
s4 = Shirt(4,"nike","sports",1000,"xlarge")

# display output
s1.showShirt()
s2.showShirt()
s3.showShirt()
s4.showShirt()