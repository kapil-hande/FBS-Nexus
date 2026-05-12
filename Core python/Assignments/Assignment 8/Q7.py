# 7. Write a program to find sum of digits of a number.

def sum_digits(n):
    s = 0
    while n > 0:
        digit = n % 10 # find the last digit
        s = s + digit # sum of last digit
        n = n // 10 # remove the last digit
    return s

num = int(input("Enter a number: "))
result = sum_digits(num)

print("Sum of digits =", result)