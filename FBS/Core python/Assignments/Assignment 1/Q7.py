
# input values
a=float(input("Enter values of a: "))
b=float(input("Enter values of b: "))
c=float(input("Enter values of c: "))

# calculate discriminant
d=b**2-4*a*c

# calculate roots
root1 = (-b + d**0.5 / (2*a))
root2 = (-b - d**0.5 / (2*a))

# print roots
print("root 1= ",root1)
print("root2= ",root2)