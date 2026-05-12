# Input number of passengers
n = int(input("Enter number of passengers: "))

# Input ticket cost
cost = float(input("Enter cost per ticket: "))

total_amount = 0

for i in range(1, n + 1):
    age = int(input("Enter age of passenger " + str(i) + ": "))
    
    if age < 12:
        amount = cost - (0.30 * cost)   # 30% discount
    elif age > 59:
        amount = cost - (0.50 * cost)   # 50% discount
    else:
        amount = cost                  # Full payment
    
    total_amount += amount

print("Total ticket amount for all passengers =", total_amount)