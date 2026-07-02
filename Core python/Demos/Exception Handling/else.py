try:
    num = int(input("Enter a number: "))
    print(10/num)
except ZeroDivisionError:
    print("You cannot divide a number by zero.")
else:
    print("The division was successful.")