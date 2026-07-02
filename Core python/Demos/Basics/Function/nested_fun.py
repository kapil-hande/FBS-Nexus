def outer():
    print("this is the outer function.")
    def inner():
        print("this is the inner function.")
    inner()
outer()   