class A:
    def greet(self):
        print("Hello from A Class")

class B(A):
    def greet(self):
        print("Hello from B class")

class C(A):
    def greet(self):
        print("Hello from C class")

class D(B, C):
    pass 

d = D()
d.greet()

print(D.__mro__)