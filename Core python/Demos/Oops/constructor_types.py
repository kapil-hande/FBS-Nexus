class Mobile:
    def __init__(self):
        print("this is the default constructor")

    def __init__(self,name,age,city):
        print("my name is: {self.name}, i am {age} year old, i am from {city}")    

m1 = Mobile()
m1 = Mobile("kapil",21,"Pune")    


