class Destructor:
    def __init__(self):
        print("constructor called")

    def __del__(self):
        print("destructor called")    

b1 = Destructor()
print(type(b1))
del b1
