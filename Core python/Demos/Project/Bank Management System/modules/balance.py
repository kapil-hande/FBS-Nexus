from db import cursor

def check_balance():

    acc_no = int(input("Enter Account Number : "))

    query = "SELECT balance FROM accounts WHERE acc_no=%s"

    cursor.execute(query, (acc_no,))

    result = cursor.fetchone()

    if result:
        print("Current Balance :", result[0])

    else:
        print("Account Not Found")