amount = int(input("Enter the amount "))
pin = int(input("Enter the pin"))
balance = 5000
password = 1234

if balance >= amount:
    if password == pin:
        print("withdraw sucessful",balance - amount)
    else:
        print("wrong pin")

else:
    print("insufficient balance!")        