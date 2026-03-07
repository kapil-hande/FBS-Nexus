marks=int(input("Enter marks : "))

if(marks>=91 and marks<=100):
    print("Grade A : ")
elif(marks>=76 and marks<=90):
    print("Grade B : ")
elif(marks>=61 and marks<=75):
    print("Grade C : ")
elif(marks>=41 and marks<=60):
    print("Grade D : ")
elif(marks>=0 and marks<=40):
    print("your are Fail ")
else:
    print("INVALID INPUT..!")                   
    