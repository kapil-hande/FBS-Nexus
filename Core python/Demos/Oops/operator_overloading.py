class Time:
    def __init__(self, h, m, s):
        self.h = h
        self.m = m
        self.s = s

    def __str__(self):
        return f"{self.h}:{self.m}:{self.s}"    

    def __add__(self,other):
        print('Add Method')

t1 = Time(5,35, 20)
t2 = Time(7, 30, 45)

print(t1 + t2)
# print(t1)
# int(t1)
# print(t1)

