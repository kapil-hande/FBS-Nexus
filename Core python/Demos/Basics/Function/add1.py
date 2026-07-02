
def addition():
    try:

        num1 = int(input("Enter number 1: "))
        num2 = int(input("Enter number 2: "))

        sum = num1 + num2 

        return f"addition of {num1} and {num2}: {sum} "
    
    except:
       print("error in addition program")

    finally:
        print("program execute sucessfully")
   
result = addition()
print(result)   


    
