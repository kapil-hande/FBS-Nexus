class A:
    def show(self):
        print("Welcome")

    def show(self,FirstName=""):
        print("welcome",FirstName)

    def show(self,FirstName="",LastName=""):
        print("Welcome",FirstName,LastName)

obj = A()
obj.show()            
obj.show("kapil")
obj.show("kapil","hande")