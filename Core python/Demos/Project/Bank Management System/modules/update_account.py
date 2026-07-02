# from db import cursor, con

# def update_account():

#     acc_no = int(input("Enter Account Number : "))

#     new_mobile = input("Enter New Mobile : ")

#     query = """
#     UPDATE accounts
#     SET mobile=%s
#     WHERE acc_no=%s
#     """

#     cursor.execute(query, (new_mobile, acc_no))

#     con.commit()

#     print("Account Updated Successfully")

from db import cursor, con

def update_account():

    acc_no = int(input("Enter Account Number : "))

    # Check account exists or not
    check_query = "SELECT * FROM accounts WHERE acc_no=%s"

    cursor.execute(check_query, (acc_no,))

    result = cursor.fetchone()

    if result is None:
        print("Account Not Found")
        return

    print("\nWhat do you want to update?")
    print("1. Name")
    print("2. Mobile Number")
    print("3. Age")

    choice = int(input("Enter Your Choice : "))

    # Update Name
    if choice == 1:

        new_name = input("Enter New Name : ")

        # Validation
        if new_name.strip() == "":
            print("Name Cannot Be Empty")
            return

        query = """
        UPDATE accounts
        SET name=%s
        WHERE acc_no=%s
        """

        cursor.execute(query, (new_name, acc_no))

    # Update Mobile Number
    elif choice == 2:

        new_mobile = input("Enter New Mobile Number : ")

        # Validation
        if len(new_mobile) != 10 or not new_mobile.isdigit():
            print("Invalid Mobile Number")
            return

        query = """
        UPDATE accounts
        SET mobile=%s
        WHERE acc_no=%s
        """

        cursor.execute(query, (new_mobile, acc_no))

    # Update Age
    elif choice == 3:

        new_age = int(input("Enter New Age : "))

        # Validation
        if new_age < 18 or new_age > 100:
            print("Invalid Age")
            return

        query = """
        UPDATE accounts
        SET age=%s
        WHERE acc_no=%s
        """

        cursor.execute(query, (new_age, acc_no))

    else:
        print("Invalid Choice")
        return

    con.commit()

    print("Account Updated Successfully")