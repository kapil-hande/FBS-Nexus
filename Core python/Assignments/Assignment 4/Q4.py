# 4. WAP to print factorial of a number .

n=int(input("Enter a Number : "))
if n<0:
    print("Factorial not possible")
fact=1
i=1
while i<=n:
    fact=fact*i
    i = i + 1
    print("factorial is :",fact)    
