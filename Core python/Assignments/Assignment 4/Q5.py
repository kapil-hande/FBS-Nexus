# 5. WAP to print Fibonacci series upto n.

n=int(input("Enter a number : "))
a=0
b=1
count=1
if n<=0:
    print("Please Enter Positive Number ")
while count<=n:
    print(a, end=" ")
    c=a+b
    a=b
    b=c
    count+=1