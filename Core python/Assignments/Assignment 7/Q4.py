""" print this pattern 04
        1 
        1 2 2 
        1 2 3 4 3
        1 2 3 4 6 5 4
        1 2 3 4 5 8 7 6 5
 """
n=5
for i in range(1,n+1):
    for j in range(n-1):
        print(' ',end=" ")

    for j in range(1,i+1):
        print(j,end=" ") 

    for j in range(i+i-2,i-1,-1):
        print(j,end=" ") 
    print()          
    