def my_decorator(add):
    def wrapper():
        print("before the back cover mobile phone.")
        add()
        print("after the adding back cover to the mobile phone.")
    return wrapper

@my_decorator
def dummy():
    print("I wear back cover to mobile phone")    

dummy()