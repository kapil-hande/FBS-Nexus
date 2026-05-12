# function to check prime number
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

# function to calculate sum of prime numbers
def sum_prime(n):
    s = 0
    for i in range(1, n+1):
        if is_prime(i):
            s = s + i
    return s

n = int(input("Enter value of n: "))
result = sum_prime(n)

print("Sum of prime numbers =", result)