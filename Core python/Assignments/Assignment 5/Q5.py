# 5. Write a program to print prime numbers between 1 to 100.

print("Prime numbers between 1 and 100 are:")

for num in range(2, 101):   # Start from 2
    count = 0
    
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1
    
    if count == 2:
        print(f"{num} it is a prime number") #if you want only prime number
    # else:
    #     print(f"{num} it is not prime number") # if you want both 