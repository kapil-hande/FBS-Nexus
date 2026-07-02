class Over:
    def __init__(self,x):
        self.x = x

    def __eq__(self, value):
        return self.x == value.x
    
    def __add__(self, other):
        return self.x + other.x

c1 = Over(100)
c2 = Over(120)

print("value equals",c1 == c2)
print("addition",c1 + c2)