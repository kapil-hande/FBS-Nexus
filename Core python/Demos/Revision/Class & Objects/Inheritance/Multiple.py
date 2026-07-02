### Multiple Inheritance 
#One class inherits from more than one class.

class Teacher:
    def teach(self):
        print("Teaching students")

class Writer:
    def write(self):
        print("Writing books")

class Professor(Teacher, Writer):
    pass

obj = Professor()
obj.teach()
obj.write()