start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Armstrong numbers between", start, "and", end, "are:")

for num in range(start, end + 1):
    temp = num
    sum = 0
    digits = len(str(num))   # Count number of digits
    
    while temp > 0:
        rem = temp % 10
        sum += rem ** digits
        temp = temp // 10
    
    if sum == num:
        print(f"{sum} is a armstrong number")
    else:
        print(f"{sum} is a armstrong number")