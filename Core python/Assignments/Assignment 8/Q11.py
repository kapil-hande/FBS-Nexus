# function to count digits
# 153 -> 1 + 5 + 3 => 1 + 125 + 27 = 153
def count_digits(num):
    count=0
    temp=num # stored original value in temp variable 
    while temp > 0:
        temp= temp // 10 # remove the last digit
        count= count + 1
    return count

# function to calculate armstrong sum
def armstrong_sum(num,digits):
    temp=num
    total=0
    while temp > 0:
        rem= temp % 10 # find the last digit
        total = total + (rem ** digits)
        temp = temp // 10
    return total

# main function 
def check_armstrong(num):
    digits=count_digits(num)
    result = armstrong_sum(num,digits)

    if result == num:
     print("Armstrong Number") 
    else:
     print("Not an Armstrong Number") 

# input 
n=int(input("Enter a Number : "))
check_armstrong(n)




