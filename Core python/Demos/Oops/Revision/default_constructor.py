class Person:
    def __init__(self):
        print("this is the default constructor method")

    def demo(self):
        print("this is the demo method...!")

p1=Person() 
p1.demo()

del p1.demo

