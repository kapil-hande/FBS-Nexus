a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
try:
    res=a//b 
    print(f"result of {a} // {b} is {res}")
    num=int(input("enter the num"))
    for i in num:
        print(i)

except ZeroDivisionError as s:
    # print("You can not Divide by 0")
    print(f"code run with exception {s}")

except ValueError as v:
    print(f"code run with exception {v}")    

except Exception as e:    
    print(f"code run with exception {e}")

else: # if no error occurs then else block will execute
    print("code run without any exception")

# finally:
#     print("code in finally block will always execute")

""" def div():
    try:
        res=a//b
        # print(f"result of {a} // {b} is {res}")
        return res
    finally: """
"""   print("code in finally block will always execute")

# try:
#    print(div())        
# finally:
#     print("code in finally block will always execute")
div() """