from threading import Thread , Lock
import time

def deposit(amt):
    lock.acquire()
    with open("balance.txt","r") as f:
        balance = int(f.read())
        balance += amt
    with open("balance.txt","w") as f:
        f.write(str(balance))
    lock.release()

def withdraw(amt):
    lock.acquire()
    with open("balance.txt","r") as f:
        balance = int(f.read())
        balance -= amt
    with open("balance.txt","w") as f:
        f.write(str(balance))
    lock.release()

lock=Lock()    
t1=Thread(name="thread1",target=deposit,args=(5000,))
t2=Thread(name="thread2",target=withdraw,args=(3000,))

t1.start()
t2.start()
print("Main Thread continues execution")