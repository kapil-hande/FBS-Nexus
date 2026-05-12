def myDecorator(fun):
    # print("This is my decorator function")
    def wrapper():
        print("This is my decorator function")
        fun()
        print("This is the end of my decorator function")
    return wrapper

@myDecorator
def greet():
    print("Good Afternoon!")

greet()
# fun = greet
# greet = wrapper