# reverse a three-digit number 

num=int(input("Enter a three-digit number : "))
unit = num % 10 # 3
num=num // 10

tens = num % 10 # 2
hundred = num // 10 # 1

# calculate the reverse number 
reverse = (unit * 100 ) + (tens * 10) + hundred

# diplay the output
print("Reversed number : ",reverse)
