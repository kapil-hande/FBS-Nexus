# 153 = 1 + 125 + 27 = 153  sum of digit and number of power should be same 

num = int(input("Enter the number: "))
temp = num # stored original value in temp 
sum = 0 

while temp > 0:
    digit = temp % 10 
    sum = sum + digit ** 3
    temp//=10

if sum == num:
    print(f"{num} is an armstrong number.")
else:
    print(f"{num} is not an armstrong number.")