# input principle, rate and time
p=float(input("Enter principle amount: "))
r=float(input("Enter rate of interest: "))
t=float(input("Enter time in year: "))

# calculate amount
total=p*(1+r/100)**t

# calculate the compound interest
compound_interest=total-p

# display result
print("compound interest= ",compound_interest)
print("rate of interest= ",total)

