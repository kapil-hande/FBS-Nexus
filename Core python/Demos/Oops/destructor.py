class BankAccount:
    def __init__(self,ac_no, bal, holder_name):
        self.ac_no = ac_no
        self.bal = bal 
        self.holder_name = holder_name

    def display(self):
        data = f"ACC NO: {self.ac_no}\n balance: {self.bal}\nholder name: {self.holder_name}"
        return data    
    
    def __del__(self):
        print("this is destructor")

b1 = BankAccount(10001,150, "kapil") # constructor calling 
# del b1 ### remove the object 
print(b1.display())

