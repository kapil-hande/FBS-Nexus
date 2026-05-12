def is_palindrome_num(n,original):
    if n == 0:
        return 0
    return (n%10) * (10**len(str(n//10)))+ is_palindrome_num(n//original)

num=int(input("Enter a number: "))

if num == is_palindrome_num(num,num):
    print("this is palindrome number")
else:
    print("Not palindrome number")

