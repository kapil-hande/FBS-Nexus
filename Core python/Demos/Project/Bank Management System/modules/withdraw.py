from db import cursor, con

def withdraw():

    acc_no = int(input("Enter Account Number : "))
    amount = float(input("Enter Amount : "))

    cursor.execute(
        "SELECT balance FROM accounts WHERE acc_no=%s",
        (acc_no,)
    )

    result = cursor.fetchone()

    if result:

        balance = result[0]

        if balance >= amount:

            query = """
            UPDATE accounts
            SET balance = balance - %s
            WHERE acc_no=%s
            """

            cursor.execute(query, (amount, acc_no))

            query2 = """
            INSERT INTO transactions(acc_no, type, amount)
            VALUES(%s,%s,%s)
            """

            cursor.execute(query2, (acc_no, "Withdraw", amount))

            con.commit()

            print("Withdrawal Successful")

        else:
            print("Insufficient Balance")

    else:
        print("Account Not Found")