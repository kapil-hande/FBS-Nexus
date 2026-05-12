num=int(input("Enter 3 digit number :"))
sum=0
while(num>0):
    sum=sum+num%10
    num=num//10
    print("sum of number of digit :",sum)