class A:
    def method(self):
        return "Method in class A"

class B(A):
    def method(self):
        return "Method in class B"
    
obj = B()
print(obj.method())
print(super(B, obj).method())
