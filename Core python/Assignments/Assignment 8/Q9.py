# 9. Program to Check if a Number is Palindrome (Using Function)

def check_palindrome(n):
    temp=n # stored original value in temp variable
    rev=0 # initialize 
    while n>0:
        digit= n % 10 # find the last digit
        rev=rev * 10 + digit # update the reverse number 
        n= n // 10 # remove the last number 
    
    # compare rev with temp
    if rev == temp:
        print(f"{rev} is a palindrome number")
    else:
        print(f"{rev} is not a palindrome number")

n=int(input("Enter a number : "))

print(check_palindrome(n)) # calling function 

