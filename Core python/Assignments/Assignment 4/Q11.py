# Program to check whether a number is Strong Number or not

num = int(input("Enter a number: "))
temp = num
sum = 0

while num > 0:
    digit = num % 10
    
    # Find factorial of digit
    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i
    
    sum = sum + fact
    num = num // 10

if sum == temp:
    print(temp, "is a Strong Number")
else:
    print(temp, "is NOT a Strong Number")