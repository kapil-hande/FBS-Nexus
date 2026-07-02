from db import cursor, con

def deposit():
    acc_no = int(input("Enter Account Number : "))
    amount = float(input("Enter Amount : "))

    # Validation for negative or zero amount
    if amount <= 0:
        print("Invalid Amount! Deposit amount must be greater than 0")
        return
    
    query = """
    UPDATE accounts
    SET balance = balance + %s
    WHERE acc_no = %s
    """

    cursor.execute(query, (amount, acc_no))

    query2 = """
    INSERT INTO transactions(acc_no, type, amount)
    VALUES(%s, %s, %s)
    """

    cursor.execute(query2, (acc_no, "Deposit", amount))

    con.commit()

    print("Amount Deposited Successfully")