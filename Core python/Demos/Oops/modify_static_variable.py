class Student:
    count = 0
    def __init__(self,roll_no,name,age):
        Student.count += 1
        self.rn = roll_no
        self.nm = name
        self.age = age

    def getData(self):
        print('ROll No: ',self.rn)
        print("Name:",self.nm)
        print("age:",self.age)
    # @staticmethod
    def totalCount():
        return Student.count

obj1 = Student(5,"kapil",21)
obj2 = Student(6,"ravi",23)
obj3 = Student(7,"pandurange",24)
obj4 = Student(8,"tushar",22)
obj5 = Student(9,"mayur",25)
obj1.getData()
print("-------------------------")
obj2.getData()
print("--------------------------")
obj3.getData()
print("---------------------------")
obj4.getData()
print("----------------------------")
obj5.getData()
print("-----------------------------")

print("total no of count: ",Student.totalCount())


