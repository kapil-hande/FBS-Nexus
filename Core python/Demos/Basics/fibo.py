num=int(input("Enter a n series: "))
a=1
b=0

for i in range(num):
    print(a,end=" ")
    c=a+b
    a=b
    b=c
