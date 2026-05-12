# 6. Write a program to print first n prime numbers.

n = int(input("Enter how many prime numbers you want: "))

count = 0
num = 2

print("First", n, "prime numbers are:")

while count < n:
    flag = 0
    
    for i in range(1, num + 1):
        if num % i == 0:
            flag += 1
    
    if flag == 2:
        print(num)
        count += 1
    
    num += 1