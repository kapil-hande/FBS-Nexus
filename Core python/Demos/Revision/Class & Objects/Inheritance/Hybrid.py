###Hybrid Inheritance
# Combination of two or more types of inheritance.

class A:
    def display1(self):
        print("Class A")

class B(A):
    def display2(self):
        print("Class B")

class C(A):
    def display3(self):
        print("Class C")

class D(B, C):
    def display4(self):
        print("Class D")

obj = D()
obj.display1()
obj.display2()
obj.display3()
obj.display4()