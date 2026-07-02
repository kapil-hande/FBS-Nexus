gender=input("Enter your gender : M/F")
age=int(input("Enter your age : "))
if (gender.lower() in ["f,F,Female,FEMALE,"]):
    if(age>=18):
     print("you are eligible for marriage")
    else:
       print("jake padhai karo saadi ka mat socho..!")
else:
    if(age>=21):
     print("you are eligible for marriage ")
    else:
      print("padhai kar le bhai saadi ka mat soch abhi..!")
