
from db import cursor, con

def create_account():

    try:

        # Name Validation
        while True:

            name = input("Enter Name : ")

            if name.replace(" ", "").isalpha():
                break

            else:
                print("Name should contain only alphabets")

        # Age Validation
        while True:

            age = int(input("Enter Age : "))

            if age > 0:
                break

            else:
                print("Enter Valid Age")

        # Mobile Validation
        while True:

            mobile = input("Enter Mobile : ")

            if mobile.isdigit() and len(mobile) == 10:
                break

            else:
                print("Enter Valid 10 Digit Mobile Number")

        balance = float(input("Enter Initial Balance : "))

        query = """
        INSERT INTO accounts(name, age, mobile, balance)
        VALUES(%s,%s,%s,%s)
        """

        values = (name, age, mobile, balance)

        cursor.execute(query, values)
        con.commit()

        acc_no = cursor.lastrowid

        print("\n===== ACCOUNT CREATED SUCCESSFULLY =====")

        print(f"Account No : {acc_no}")
        print(f"Name       : {name}")
        print(f"Age        : {age}")
        print(f"Mobile     : {mobile}")
        print(f"Balance    : ₹{balance}")

    except Exception as e:
        print("Error :", e)