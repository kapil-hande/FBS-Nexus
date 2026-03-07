# 9. Input 5 subject marks from user and display grade(eg.First class,Second class ..)

# take 5 subject marks from user 
m1=float(input("Enter your m1 marks : "))
m2=float(input("Enter your m2 marks : "))
m3=float(input("Enter your m3 marks : "))
m4=float(input("Enter your m4 marks : "))
m5=float(input("Enter your m5 marks : "))

# total marks calculate
total=m1+m2+m3+m4+m5

# calculate the percentage 
percentage= (total / 5) 

# check grade using conditions 
if percentage>=60:
    print("Grade : first class ")
elif percentage>=50:
    print("Grade : second class ")
elif percentage>=35:
    print("Grade : third class ")
else:
    print("Grade : Fail..!")        


