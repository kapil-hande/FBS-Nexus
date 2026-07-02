
from db import cursor

def transaction_history():

    try:

        acc_no = int(input("Enter Account Number : "))

        query = """
        SELECT * FROM transactions
        WHERE acc_no = %s
        """

        cursor.execute(query, (acc_no,))

        results = cursor.fetchall()

        if results:

            print("\n========== TRANSACTION HISTORY ==========")

            for row in results:

                print("-----------------------------------")
                print(f"Transaction ID : {row[0]}")
                print(f"Account No     : {row[1]}")
                print(f"Type           : {row[2]}")
                print(f"Amount         : ₹{row[3]}")
                print(f"Date           : {row[4]}")

        else:
            print("No Transaction Found")

    except Exception as e:
        print("Error :", e)