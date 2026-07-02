class BankAccount:
    def __init__(self):
        self.__balance = 1000   # Private variable

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print("Balance =", self.__balance)

obj = BankAccount()
obj.deposit(500)
obj.show_balance()

# Name Mangling
print(obj._BankAccount__balance)
