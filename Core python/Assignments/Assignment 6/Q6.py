""" print this pattern 06
        0 
        0 1 2 
        0 1 2 3 4
        0 1 2 3 4 5 6
        0 1 2 3 4 5 6 7 8
 """
for i in range(1,6):
    for j in range(1,6-1):
        print(" ",end=" ")
    for k in range(2*i-1):
        print(k,end=" ")    
    print()    