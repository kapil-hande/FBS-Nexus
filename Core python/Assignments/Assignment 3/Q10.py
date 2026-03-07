# 10. Write a program to check if person is eligible to marry or not (male age >=21 and female age>=18)

# take input from user 
gender=input("Enter your gender : ")
age=int(input("Enter your age : "))

# check conditions 
if gender.lower()=="male":
  if age>=21:
      print("eligible for marriage ")
  else:
     print("not eligible for marriage ")
else:
   if gender.lower()=="female":
      if age>=18:
         print("eligible for marriage ")
      else:
         print("not eligible for marriage ")
   else:
      print("Invalid Input..!")