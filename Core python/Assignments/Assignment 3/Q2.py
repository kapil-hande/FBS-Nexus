# 2. Write a program to input any alphabet and check whether it is vowel or consonant.

ch=input("Enter a alphabet : ")

if(ch== 'a' or ch=='e'or ch=='i'or ch=='o'or ch=='u' or ch=='A' or ch=='E' or ch=='I'or ch=='O' or ch=='U'):
    print("it is a Vowel ")  
elif(ch.isalpha()):
    print("Invalid Input..!")
else:
    print("it is a Consonant ")    