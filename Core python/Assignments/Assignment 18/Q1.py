class Complex:
    def __init__(self,real=0,imag=0):
        self.real = real 
        self.imag = imag

    def __del__(self):
        print("Complex Object Destroyed") 

    def __add__(self,other):
        return Complex(
            self.real + other.real,
            self.imag + other.imag     
        )
    def __sub__(self,other):
        return Complex(
            self.real - other.real,
            self.imag - other.imag
        )
    
    def Display(self):
        print(f"{self.real} + {self.imag}i")

c1 = Complex(5,3)
c2 = Complex(2,1)

c3 = c1 + c2 
c4 = c1 - c2 

print("Addition: ")
c3.Display()
print("substraction: ")
c4.Display()
