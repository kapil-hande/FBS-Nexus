def strong(n):
    temp=n # orignal in temp 
    sum=0
    while (temp>0):
        for i in range(n):
            if i % temp == 0:
                sum=sum+i

    if sum == temp:
        print("this strong number")
    else:
        print("this is not strong number")


strong(5) # calling function 