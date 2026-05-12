class Father:
    def skills_father(self):
        print("Father knows farming")

class Mother:
    def skills_mother(self):
        print("Mother knows cooing")

class Child(Father, Mother):
    def skills_child(self):
        print("Child Knows Programming")     

# create object
c = Child()

c.skills_father()
c.skills_mother()
c.skills_child()

