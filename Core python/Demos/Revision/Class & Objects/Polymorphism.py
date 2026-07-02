class Cat:
    def sound(self):
        print("Cat says Meow")

class Dog:
    def sound(self):
        print("Dog says Bark")

def make_sound(obj):
    obj.sound()

c = Cat()
d = Dog()

make_sound(c)
make_sound(d)