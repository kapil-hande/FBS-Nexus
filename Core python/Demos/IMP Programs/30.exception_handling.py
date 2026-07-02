
try:
    a = int(input("Enter the First number."))
    b = int(input("Enter the second number."))

    print(a/b)

except Exception as e:
    print("we can not divide by zero.",e)

else:
    print("no error in (prgrame) try block.") 

finally:
    print("program execution completed!")
 