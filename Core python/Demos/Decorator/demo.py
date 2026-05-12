def outer(func):
    def inner():
        print("Before")
        func()
    return inner
print("This is the outer function")
@outer
def display():
    print("This is the display function")
display()
