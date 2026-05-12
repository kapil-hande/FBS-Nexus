# Q1.WAP to print all even numbers until n.

#take input from user 
num=int(input("Enter a number : "))
i=1
while i<num:
    if i%2==0:
        print(i)
        i+=1