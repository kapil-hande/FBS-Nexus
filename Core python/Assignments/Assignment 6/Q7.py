""" print this pattern 07
        A 
        A B C 
        A B C D E
        A B C D E F G
        A B C D E F G H I
 """
for i in range(1,6):
    for j in range(1,6-1):
        print(" ",end=" ")
    for k in range(1,2*i):
        print(chr(k+64),end=" ") 
    print()       

