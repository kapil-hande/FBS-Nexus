import math

# input radius
radius = float (input("Enter radius of circle: "))

# calculate area 
area = math.pi * radius * radius

# calculate circumference
circumference=math.pi*2 * radius

# display results
print("area of circle =", area)
print("circumference of circle =",circumference)