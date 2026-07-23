class Admin:
    def __init__(self):
        self.ds = self.Datastore()
        ch = 0
        while(ch != '6'):
            print('''Please select option: 
                  1. add emp 
                  2. upd emp 
                  3. del emp
                  4. search emp 
                  5. show all emp 
                  6. logout 
                  ''')
            ch = input("Enter choice: ")
            if (ch == '1'):
                self.addEmp() 
            elif(ch == '5'):
                pass 
            elif(ch == '6'):
                print("logged out...")
            else:
                print("Invalid credentials!")

    def addEmp(self):
        # print('add Emp')
        id = input('Enter ID": ')
        name = input('Enter Name: ')
        sal = float(input("Enter salary: "))
        dept = input("Enter department: ")
    def showAllEmp(self):
        pass 

if (__name__ == '__main__'):
    Admin()    