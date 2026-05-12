# wihtout passing parameter (without input)
# with returning value     (with output)

def add():
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))

    sum= num1 + num2 

    return sum

# res=add()
# print(res)

print("addition: ", add())