# find sum of digits of a three-digit number

num=int(input("Enter a three-digit number : "))
unit=num%10
num=num//10

tens=num % 10
hundred=num // 10

# calculate the sum of number
sum_digit = hundred + tens + unit

# sum_digit = (num // 100) + ((num //10)% 10) + (num % 10)

# display the output
print("sum of digits =",sum_digit)
