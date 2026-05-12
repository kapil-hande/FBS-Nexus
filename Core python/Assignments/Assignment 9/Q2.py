# write a program to check if given number is armstrong or not using reursive function.

def armstrong(n, p):
    if n== 0:
        return 0
    return (n % 10) ** p + armstrong(n // 10, p)

num = 153
power = len(str(num))

if armstrong(num,power) == num:
    print("Armstrong")
else:
    print("Not Armstrong")