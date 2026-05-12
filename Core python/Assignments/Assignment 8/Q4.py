def sum_odd(n):
    sum=0
    for i in range(1,n+1):
        if i%2!=0:
            sum=sum+i
    return sum
n=int(input("Enter a number: "))
result=sum_odd(n)
print("sum of all odd no. is = ",result)