from modules.create_account import create_account
from modules.deposit import deposit
from modules.withdraw import withdraw
from modules.balance import check_balance
from modules.view_all_account import view_all_accounts
from modules.update_account import update_account
from modules.delete_account import delete_account
from modules.transaction import transaction_history

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")

    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. View All Accounts")
    print("6. Update Account")
    print("7. Delete Account")
    print("8. Transaction History")
    print("9. Exit")

    choice = int(input("Enter Choice : "))

    if choice == 1:
        create_account()

    elif choice == 2:
        deposit()

    elif choice == 3:
        withdraw()

    elif choice == 4:
        check_balance()

    elif choice == 5:
        view_all_accounts()

    elif choice == 6:
        update_account()

    elif choice == 7:
        delete_account()

    elif choice == 8:
        transaction_history()

    elif choice == 9:
        print("thank you...!")
        break

    else:
        print("Invalid Choice")

        