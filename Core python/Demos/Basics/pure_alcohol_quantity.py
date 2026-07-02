liquor_ml = int (input("Enter the quantity of liquor in ml: "))
ABV = float (input("Enter the ABV (Alcohol by Volume) percentage: "))

pure_alcohol_ml = round((liquor_ml * ABV) / 100, 2)

print(f"The quantity of pure alcohol in the drink is: {pure_alcohol_ml} ml")
