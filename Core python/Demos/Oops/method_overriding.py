class Animal:
    def speak(self):
        print("Animal speaks")
    
class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog barks")

c1 = Dog()
c1.speak()        