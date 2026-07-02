#display larger string without built in functions

s1= input("Enter first string: ")
s2= input("Enter second string: ")

c1=0
for i in s1:
    c1+=1

c2=0
for i in s2:
    c2+=1

if c1 > c2:
    print("larger string:",s1)
else:
    print("larger string:",s2)    