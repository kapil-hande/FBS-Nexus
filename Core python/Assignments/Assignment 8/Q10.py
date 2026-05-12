def check_leap(year):
    if (year % 400==0) or (year % 4==0) or year % 100 !=0:
        print("Leap Year!")
    else:
        print("Not Leap Year!")

year=int(input("Enter a number : "))
result=check_leap(year) # function calling and stored to result variable

print(result) # display the output