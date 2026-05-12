# 2. Write a program to calculate area of circle 

#program to calculate area of circle 
def area_circle(r):
    area=3.14 * r * r

    return area
# take input from user
r=int(input("Enter a radius: "))

# function returned value stored in result variable
result=area_circle(r)

#diplayed the output of the program
print("area of circle = ",result)