# 3. Write a program to input angles of a triangle and check whether triangle is valid or not.

angle1=eval(input("Enter a angle1 : "))
angle2=eval(input("Enter a angle2 : "))
angle3=eval(input("Enter a angle3 : "))

sum=angle1 + angle2 + angle3

if (sum==180 and angle1>0 and angle2>0 and angle3>0):
    print("Triangle is valid")
else:
    print("Triangle is not valid")    

