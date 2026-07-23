def main():
    ch = 0
    while(ch !='2'):
        print('''Please Select Option: 
              1. login
              2. Exit''')
        ch = input("Enter Choice: ")
        if(ch == '1'):
            pass 
        elif(ch == '2'):
            print('thank you for choosing us!')
        else:
            print("Invalid choice...!")

def login():
    print("############# LOGIN PAGE #############")
    uname = 'admin' 
    passw = '1234'
    username = input("Enter user name: ") 
    password = input("Enter password: ") 
    if(uname == username and passw == password):
        print("logged in sucessfull....!")
    else:
        print("Invalid credentials...!")         

if(__name__ == "__main__"):
    main()    
    login()     

    