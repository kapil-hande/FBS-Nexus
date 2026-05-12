def addEmp(id, name, sal, dept):
    if(id not in emp_detail.keys()):
        emp_detail[id]=[id,name,sal,dept]
        return "Employee added."
    else:
        return f"{id} already available."

def updateEmp(id):
    if(id in emp_detail):

        print("if don't want to change the field, the ")
        name= input(f"Enter new name({emp_detail[1]}) or emp[1]")
        sal= float(input(f"Enter new salary({emp_detail[2]}) or emp[2]"))
        dept=input(f"Enter new department({emp_detail[3]}) or emp[3]")
    else:
        return  f"{id} not exist."


emp_detail={ }

def main():
    ch=0
while(True):
    print("please select option\n" ,
    "1. Add emp\n" 
    "2. show all emp\n" 
    "3. update emp\n" 
    "4. delete emp\n" 
    "5. search emp\n" 
    "6. Exit ")

    ch= input("Enter choice: ")
    if(ch == '1'):
        id = input("Enter ID: ")
        name = input("Enter Name: ")
        sal = float("Enter salary: ")
        dept = input("Enter department ")
        res = addEmp(id,name,sal,dept)
        print(res)
    elif(ch == '2'):
        pass 
    elif(ch =='3'):
        pass 
    elif(ch =='4'):
        pass 
    elif(ch =='5'):
        pass 
    elif(ch =='6'):
        print("Thank you...!")
    else:
        print("Invalid Choice")

main() # function calling        