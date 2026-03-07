# 11. Accept age of five people and also per person ticket amount and then calculate total
# amount to ticket to travel for all of them based on following condition :

# a. Children below 12 = 30% discount
# b. Senior citizen (above 59) = 50% discount
# c. Others need to pay full.

total_amount=0

for i in range(1,6):
    print("\nperson",i)
age=int(input("Enter your age : "))
ticket_amount=int(input("Enter your ticket_amount : "))

if age<12:
    discount=ticket_amount * 30 / 100

elif age>59:
    discount=ticket_amount * 50 / 100

else:
    discount=0

    # calculate final amount
    final_amount = ticket_amount - discount
    print("Final ticket amount for this person : ",final_amount)

    # add to total amount
    total_amount += final_amount
    print("total amount : ",total_amount)
