#1. special method
# 2. called automatically when object of that class is created.
# 3. used __init__ as a constructor name
# 4. used to initialize the state of object 
# 5. used to implement compulsory tasks 
class Person:
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address

    def getData(self):
        print("name: ",self.name)
        print("age: ",self.age)
        print("address: ",self.address)

p1 = Person("kapil",22, "nanded")
p1.getData()
