def greet():
    print("Good Afternoon!")

def myDecorator(fun): # fun = greet() 
    print("This is my decorator function")
    fun()
    print("This is the end of my decorator function")

    # greet()    

myDecorator(greet)

# fun = greet()
# fun()
