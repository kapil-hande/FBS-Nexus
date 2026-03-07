balance = 5000
pin = 1234

entered_pin = int(input("Enter PIN: "))

if entered_pin == pin:
    amount = int(input("Enter amount: "))
    
    if amount <= balance:
        print("Transaction Successful")
        print("Remaining Balance:", balance - amount)
    else:
        print("Insufficient Balance")
else:
    print("Wrong PIN")
