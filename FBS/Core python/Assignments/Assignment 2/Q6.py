# calculate total salary of employee
basic=float(input("Enter basic salary : "))
da=(10 * basic )/100
ta=(12 * basic )/100
hra=(15 * basic )/100

# calculate the total basic
total=basic + da + ta + hra

# display the output
print("DA =",da)
print("TA =",ta)
print("HRA =",hra)
print("total salary =",total)
