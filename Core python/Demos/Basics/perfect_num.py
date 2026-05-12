#take input number 
num=int(input("Enter a Number : "))
sum=0

for i in range(1,num):
    if num%i==0:
        sum=sum+i

        if sum==num:
            print(f"{sum} is perfect Number")

        else:
            print(f"{sum} is not a perfect number")

