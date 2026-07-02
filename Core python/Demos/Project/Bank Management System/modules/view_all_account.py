from db import cursor

def view_all_accounts():

    query = "SELECT * FROM accounts"

    cursor.execute(query)

    results = cursor.fetchall()

    if results:

        print("\n========== ALL ACCOUNT DETAILS ==========\n")

        for result in results:

            print("Account No :", result[0])
            print("Name       :", result[1])
            print("Age        :", result[2])
            print("Mobile     :", result[3])
            print("Balance    :", result[4])

            print("-----------------------------------")

    else:
        print("No Records Found")