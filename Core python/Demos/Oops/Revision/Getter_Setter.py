class Student:
    college = "FBS"
    totalStudent = 0

    def __init__(self, rollno, name, age):
        self.rollNo = rollno
        self.name = name
        self.age = age

        Student.totalStudent += 1

    # @staticmethod
    # def getTotalStudent():
    #     return Student.totalStudent

 

    def Display(self):
        print(f"Student Info:\n"
              f"RollNo: {self.rollNo}\n"
              f"Student_Name: {self.name}\n"
              f"Student_Age: {self.age}")

#Student Ends here

class PlStudent(Student):
    def __init__(self, rollno, name, age,sal):
        super().__init__(rollno, name, age)
        self.sal=sal

    def setsal(self,sal):
        self.sal=sal

    def getsal(self):
        return self.sal    
        # self.rollNo = rollno
        # self.name = name
        # self.age = age
        # self.sal=sal
        # Student.totalStudent += 1

    # @staticmethod
    # def getTotalStudent():
    #     return Student.totalStudent

    def Display(self):
        super().Display()
        print(f"PlStudent_sal: {self.sal}")


c1 = PlStudent(101, "kapil", 21,50000)
c1.Display()
c1.setsal(79000)
print("updated salary",c1.getsal())
