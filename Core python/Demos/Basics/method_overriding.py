class dog:
    def sound(self):
        print("bark")

class cat:
    super().sound()
    def sound(self):
        print("meow")
c1 = cat()
# c2 = dog()
# c2.sound()
c1.sound()
# for animal in (dog(), cat()):
#     animal.sound() 
