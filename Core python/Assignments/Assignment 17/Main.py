# Base Class
class Student:

    def __init__(self, studentId=0, name="", age=0, percentage=0):
        self.studentId = studentId
        self.name = name
        self.age = age
        self.percentage = percentage

    def accept(self):
        self.studentId = int(input("Enter Student ID: "))
        self.name = input("Enter Name: ")
        self.age = int(input("Enter Age: "))
        self.percentage = float(input("Enter Percentage: "))

    def calculateRank(self):
        if self.percentage >= 75:
            return "Distinction"
        elif self.percentage >= 60:
            return "First Class"
        elif self.percentage >= 50:
            return "Second Class"
        else:
            return "Pass"

    def display(self):
        print(self)

    def __str__(self):
        return (f"ID: {self.studentId}, Name: {self.name}, "
                f"Age: {self.age}, Percentage: {self.percentage}, "
                f"Rank: {self.calculateRank()}")


# Derived Class EnggStudent
class EnggStudent(Student):

    def __init__(self, studentId=0, name="", age=0,
                 percentage=0, branch="", internalMarks=0):
        super().__init__(studentId, name, age, percentage)
        self.branch = branch
        self.internalMarks = internalMarks

    def accept(self):
        super().accept()
        self.branch = input("Enter Branch: ")
        self.internalMarks = float(input("Enter Internal Marks: "))

    def calculateRank(self):
        total = self.percentage + (self.internalMarks / 10)

        if total >= 80:
            return "Excellent"
        elif total >= 65:
            return "Very Good"
        elif total >= 50:
            return "Good"
        else:
            return "Average"

    def display(self):
        print(self)

    def __str__(self):
        return (super().__str__() +
                f", Branch: {self.branch}, Internal Marks: {self.internalMarks}")


# Derived Class MedicalStudent
class MedicalStudent(Student):

    def __init__(self, studentId=0, name="", age=0,
                 percentage=0, specialization="", internshipMarks=0):
        super().__init__(studentId, name, age, percentage)
        self.specialization = specialization
        self.internshipMarks = internshipMarks

    def accept(self):
        super().accept()
        self.specialization = input("Enter Specialization: ")
        self.internshipMarks = float(input("Enter Internship Marks: "))

    def calculateRank(self):
        total = self.percentage + (self.internshipMarks / 10)

        if total >= 85:
            return "Outstanding"
        elif total >= 70:
            return "Excellent"
        elif total >= 55:
            return "Good"
        else:
            return "Pass"

    def display(self):
        print(self)

    def __str__(self):
        return (super().__str__() +
                f", Specialization: {self.specialization}, "
                f"Internship Marks: {self.internshipMarks}")


# College Class
class College:

    def __init__(self, size):
        self.students = []
        self.size = size

    def AddStudent(self, student):
        if len(self.students) < self.size:
            self.students.append(student)
            print("Student Added Successfully")
        else:
            print("College Capacity Full")

    def GetStudent(self, studentId):
        for s in self.students:
            if s.studentId == studentId:
                return s
        return None

    def RemoveStudent(self, studentId):
        for s in self.students:
            if s.studentId == studentId:
                self.students.remove(s)
                print("Student Removed")
                return
        print("Student Not Found")

    def __str__(self):
        result = "\nCollege Student List\n"
        result += "-" * 40 + "\n"

        for s in self.students:
            result += str(s) + "\n"

        return result


# Main Program
college = College(5)

e1 = EnggStudent(101, "Rahul", 20, 78, "Computer", 18)
m1 = MedicalStudent(201, "Priya", 21, 82, "Cardiology", 19)

college.AddStudent(e1)
college.AddStudent(m1)

print(college)

student = college.GetStudent(101)
if student:
    print("\nFound Student:")
    print(student)

college.RemoveStudent(201)

print("\nAfter Removing Student:")
print(college)