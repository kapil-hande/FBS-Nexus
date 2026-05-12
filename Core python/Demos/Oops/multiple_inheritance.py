class A:
    def display(self):
        print("this is the super class method")

class B:
    def display(self):
        print("this is the sub class method")

class C(B,A):
    def show():
        print("this is the show method")

c1 = C()
c1.display()