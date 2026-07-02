### Single Inheritance
# One class inherits from another class.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

obj = Dog()
obj.sound()
obj.bark()