num = int(input("Enter the number: "))

temp = num 

reverse = 0 

while temp > 0:
    # find the last digit 
    digit = temp % 10 
    # update the value
    # reverse = reverse * 10 + digit 
    # remove the last digit 
    temp //= 10

print("the reversed number is: ",reverse)
