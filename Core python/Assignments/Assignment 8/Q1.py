
# 1. Write a program to calculate area of rectangle 

# function to calculate area of rectangle
def area_rectangle(length,width):
    area= length * width
    return area
# input from user 
length=int(input("Enter a length: "))
width=int(input("Enter a Width: "))

# function call
result=area_rectangle(length,width) 

#OutPut
print("area of rectangle = ",result)