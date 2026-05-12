# 7. Write a program to solve the following series :
# a. 1! + 2! + 3! + 4! + .....n!
# b. N + N^2 + N^3+N^4 .....+N^N (here ^ means exponent)
# c. Find the sum of a geometric series from 1 to n where the common ratio is 2.
# d. S = a + a2 / 2 + a3 / 3 + ...... + a10 / 10
#x = float(input("Enter value of x: "))

n = int(input("Enter value of n: "))
sum = 0
sign = 1
denominator = 1

for i in range(1, n + 1):
    x = float(input("Enter value of x: "))
    term = (x ** i) / denominator
    sum += sign * term
    sign = -sign
    denominator += 2

print("Sum of series =", sum)

print("a. 1! + 2! + 3! + 4! + .....n!")
n = int(input("Enter value of n: "))
sum = 0

for i in range(1, n + 1):
    fact = 1
    for j in range(1, i + 1):
        fact *= j
    sum += fact

print("Sum of series =", sum)

print("b. N + N^2 + N^3+N^4 .....+N^N (here ^ means exponent)")
N = int(input("Enter value of N: "))
sum = 0

for i in range(1, N + 1):
    sum += N ** i

print("Sum of series =", sum)

print("c. Find the sum of a geometric series from 1 to n where the common ratio is 2.")
n = int(input("Enter number of terms: "))
sum = 0
term = 1

for i in range(n):
    sum += term
    term *= 2

print("Sum of geometric series =", sum)

print("d. S = a + a2 / 2 + a3 / 3 + ...... + a10 / 10")
a = float(input("Enter value of a: "))
sum = 0

for i in range(1, 11):
    sum += (a ** i) / i

print("Sum of series =", sum)


x = float(input("Enter value of x: "))
n = int(input("Enter number of terms: "))

sum = 0
sign = 1
denominator = 1

for i in range(1, n + 1):
    term = (x ** i) / denominator
    sum += sign * term
    sign = -sign
    denominator += 2

print("Sum of series =", sum)

print("x = float(input(Enter value of x: ))")
x = float(input("Enter value of x: "))
n = int(input("Enter number of terms: "))

sum = 0
sign = 1
denominator = 1

for i in range(1, n + 1):
    term = (x ** i) / denominator
    sum += sign * term
    sign = -sign
    denominator += 2

print("Sum of series =", sum)