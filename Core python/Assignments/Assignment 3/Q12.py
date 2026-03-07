# 12. Write a program to check if given 3 digit number is a palindrome or not.

num=int(input("Enter a 3-digit Number : "))

# store the number in another variables 
original=num

#extract digits
digit1=num%10
num=num//10

digit2=num%10
num=num//10

digit3=num%10

#reverse from number 
reverse=digit1 * 100 + digit2 * 10 + digit3

# compare the old value to new value
if reverse == original:
    print("palindrome Number ")
else:
    print("Not a Palindrome Number ")    
