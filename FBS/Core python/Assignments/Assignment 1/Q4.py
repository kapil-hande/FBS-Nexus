#input principle, rate and time
p=float(input("Enter principle amount: "))
r=float(input("Enter rate of interest: "))
t=float(input("Enter time in years: "))

# claculate simple interest
SI=(p*r*t)/100

# display result
print("simple Interest= ",SI)