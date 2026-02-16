# input distance
ft=float(input("Enter distance in feet : "))
inch=float(input("Enter distance in inches : "))

# convert into meters
meters=(ft*0.3048)+(inch*0.0254)

# convert meters into centimeter
centimeter=meters*100

# display result
print("distance in meters = ", meters,'m')
print("distance in centimeter =",centimeter,'cm')