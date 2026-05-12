#input the starting number (start)
start=int(input("Enter a starting number : "))
#input the ending number (end)
end=int(input("enter a ending number : "))
#input the divisor number
num=eval(input("Enter a divisior :"))

for i in range(start,end+1):
    if i%num==0:
        print(i)
        