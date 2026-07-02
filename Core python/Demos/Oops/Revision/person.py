class Person:
    def setData(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address

    def getData(self):
        print("name: ",self.name)
        print("age: ",self.age)
        print("address: ",self.address)

p1 = Person()
p1.setData("kapil",22, "nanded")
p1.getData()

