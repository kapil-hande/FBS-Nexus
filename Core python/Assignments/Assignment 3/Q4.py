# 4. Write a program to input all sides of a triangle and check whether triangle is valid or not 

side1=eval(input("Enter a side 1 : "))
side2=eval(input("Enter a side 2 : "))
side3=eval(input("Enter a side 3 : "))

if ( side1 + side2 > side3 and 
     side1 + side3 > side2 and 
     side2 + side3 > side1
   ):
    print("triangle Is a Valid")
else:
    print("triangle Is Not Valid")
