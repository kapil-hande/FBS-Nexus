class Bank:
    def __init__(self,balance):
        self.balance = balance 

    def set(self,amount):
        self.balance = amount 

    def get(self):
        return self.balance 

    def __str__(self):
        return self.balance 

b = Bank(15000)
print(b.__str__())     

b.set(175000)
print(b.get())