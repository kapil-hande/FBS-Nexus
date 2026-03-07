#input electricity units 
units = float (input("Enter number of electricity units: "))
bill=0

#calculate bill according to given conditions
if units <=50:
    bill=units * 0.50
elif units <=150:
    bill (50 * 0.50) + ((units-50) * 0.75)
elif units <=150:
    bill=(50 * 0.50) + (100 * 0.75) + ((units-150)* 1.20)

else:
    bill=(50 * 0.50) + (100 * 0.75) + (100 * 1.20) + ((units - 250) * 1.50)

#calculate surcharge(20%)
surcharge=bill * 0.20
total_bill = bill + surcharge

print("Electricity bill (without surcharge): ",bill)
print("surcharge (20%): ",surcharge)
print("tatal Electricity bill: ",total_bill)