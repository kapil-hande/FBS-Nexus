### static variable 
#1. class level variable 
#2. access using class name and object name 
#3. only onr copy is created 
#4. shared to all objects

### non-static variable variable 
#1. object level variable / instance variable 
#2. access using the object name
#3. no. of copies created according to the no.of object created 
#4. Individual to object

class BankAccount:
    bank_name = " state bank of india FC Road "
    
    def __init__(self,holder_name, acc_no, bal):
        self.holder_name = holder_name
        self.acc_no = acc_no
        self.bal = bal 

    def getData(self):
        return f"Holder Name: {self.holder_name}\n Acount No. {self.acc_no}\n Balance: {self.bal}"    
    @staticmethod #decorator 
    def getBankName():
        return f"Bank Name: {BankAccount.bank_name}"
    
    def setBankName(name):
        BankAccount. bank_name = name 

b1 = BankAccount('kapil',1552,500000)
print(b1.acc_no)
print(BankAccount.bank_name)
print(b1.bank_name) 

print("##############################")

print(b1.getData()) 
BankAccount.setBankName("SBI, JM Road")
print(BankAccount.getBankName())      
print(b1.getBankName())