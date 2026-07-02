from db import cursor, con

def delete_account():

    acc_no = int(input("Enter Account Number : "))

    query = "DELETE FROM accounts WHERE acc_no=%s"

    cursor.execute(query, (acc_no,))

    con.commit()

    print("Account Deleted Successfully")