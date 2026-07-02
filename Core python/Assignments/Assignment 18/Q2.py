class Distance:
    def __init__(self,km=0,m=0,cm=0):
        self.km = km
        self.m = m 
        self.cm = cm 

    def __del__(self):
        print("Distance Object Destroyed")

    def __add__(self,other):
        km = self.km + other.km 
        m = self.m + other.m 
        cm = self.cm + other.cm

        m += cm // 100 
        cm = cm % 100 

        km += m // 1000
        m = m % 1000

        return Distance (km,m,cm)

    def Display(self):
        print(f"{self.km} km {self.m} m {self.cm} cm")  

d1 = Distance(2,500,80)
d2 = Distance(3,700,50)

d3 = d1 + d2 
print("Total Distance: ")
d3.Display()