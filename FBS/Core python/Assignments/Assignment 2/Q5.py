# calculate selling price of book 
cost_price=float(input("Enter cost price of book : "))
discount_price=float(input("Enter discount price of book : "))

#calculate discount price
discount_price=(cost_price * discount_price)//100

# calculate selling price
selling_price=cost_price - discount_price

# display output
print("you got discount in book :",discount_price,'rupees.')
print("selling price is : ",selling_price)
