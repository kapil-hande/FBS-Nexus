###Hierarchical Inheritance
# Multiple classes inherit from one class.

class Person:
    def details(self):
        print("Person details")

class Student(Person):
    def study(self):
        print("Student is studying")

class Employee(Person):
    def work(self):
        print("Employee is working")

s = Student()
e = Employee()

s.details()
s.study()

e.details()
e.work()