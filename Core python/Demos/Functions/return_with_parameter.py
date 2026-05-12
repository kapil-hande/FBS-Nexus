#with passing (with input)
#with returning value (with output)

def add(num1 , num2):
    #sum=num1 + num2
    # return sum

    return num1 + num2

num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))

res=add(num1,num2) 
print(f"addition of {num1} and {num2} is {res}.")