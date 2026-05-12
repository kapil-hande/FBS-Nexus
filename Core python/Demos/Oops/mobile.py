#1. special method 
#2. constructor is called automatically when object of that class is created
#3. use __init__ as method name
#4. to execute mandatory task.

class mobile:
    def __init__(self,brand,processor,storage,price):
        self.brand = brand
        self.processor = processor
        self.storage = storage
        self.price = price

    def getData(self):
        print("brand: ",self.brand) 
        print("processor: ",self.processor)
        print("storage: ",self.storage)
        print("price: ",self.price)
   
m1 = mobile('samsung','snapdragon 8-gen','1TB',170000)  
m1.getData()
