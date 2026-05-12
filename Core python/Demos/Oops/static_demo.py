### static variable 
#1. Class level variable 
#2. use class name to access 
#3. single copy will created and shared to all objects

### Non-static variable 
#1. Object-level (instance-level) variable 
#2. use object name to object name access 
#3. copies created according to the no. of objects.

class BankAccount:
    branch = "SBI, FC-Road"
    def __init__(self,ac_no, bal, holder_name):
        self.ac_no = ac_no
        self.bal = bal 
        self.holder_name = holder_name

    def display(self):
        data = f"ACC NO: {self.ac_no}\n balance: {self.bal}\nholder name: {self.holder_name}\n branch name: {BankAccount.branch}"
        return data    
    

b1 = BankAccount(10001,150, "kapil")
b2= BankAccount(10002,200,"tushar")
print(b1.ac_no)
print(b1.display())
print("------------------")

print(b2.display())
