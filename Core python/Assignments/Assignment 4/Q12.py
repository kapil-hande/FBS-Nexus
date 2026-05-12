# Program to check Armstrong Number

num = int(input("Enter a number: "))
temp = num
digits = len(str(num))   # Count number of digits
sum = 0

while num > 0:
    digit = num % 10
    sum = sum + (digit ** digits)
    num = num // 10

if sum == temp:
    print(temp, "is an Armstrong Number")
else:
    print(temp, "is NOT an Armstrong Number")