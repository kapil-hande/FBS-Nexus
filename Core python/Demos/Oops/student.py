class Student:
    def setData(self,roll_no, name, age):
        self.rn=roll_no
        self.nm=name
        self.age=age
        print(f"my name is {name}\nmy roll_no is {roll_no}\nmy age is {age}")

    def getData(self,roll_no, name, age):
        self.rn=roll_no
        self.nm=name
        self.age=age
        print(f"my name is {name}\nmy roll_no is {roll_no}\nmy age is {age}")
    
obj1 = Student()
obj1.setData(5,"kapil",21)
print("------------------------------")
obj2 = Student()
obj2.getData(3,"pandurang",23)

# self is the naming conventional 
# self is involking (referes to) the current class object 

