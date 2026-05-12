# 5. Write a program to find factorial using recursion.

def fact(n):
    if n==0:
        return 1
    return n * fact(n-1)
print(fact(5))