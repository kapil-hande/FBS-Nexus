class Person:
    def __init__(self, name):
        self.name = name

class student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

class Employee(student):
    def __init__(self, name, roll, salary):
        super().__init__(name, roll)
        self.salary = salary

class D(student,Employee):
    def __init__(self, name, roll, salary):
        super().__init__(name, roll, salary)

obj = D("John", 101, 50000)
obj1 = Employee("Alice", 102, 60000)
print(obj.name, obj.roll, obj.salary)
print(obj1.name, obj1.roll, obj1.salary)
