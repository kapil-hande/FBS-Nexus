# 8. Write a program find reverse of a number give me algorithm using function
""" 
def reverse_num(n):
    rev=0
    while n>0:
        digit = n % 10 # find last digit number
        rev=rev * 10 + digit # update reverse number 
        n= n // 10 # remove the last digit
    return rev 
n=int(input("Enter a number : "))
result=reverse_num(n)
print("reversed number : ",result) """

def reverse_num(n): #123
    rev=0
    while n>0:
        digit=n % 10 # find the last digit #3
        print(digit) # print the last digit #3
        n= n // 10 # remove the last digit #3
    return rev #21
n=int(input("Enter a number : "))
result=reverse_num(n)
print("reversed number : ",result)