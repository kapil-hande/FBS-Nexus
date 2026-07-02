num = int(input("Enter the number: "))

temp = num 
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit **3
    temp = temp // 10

if sum == num:
    print(f"{num} is the armstrong number")
else:
    print(f"{num} is not armstrong number")