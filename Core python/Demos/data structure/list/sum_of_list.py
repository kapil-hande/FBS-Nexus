import sys
li=[10,20,30,40,50]
li1=[]
sum=0

for i in range(0,len(li)):
    sum = sum + li[i]

    print("sum of digit",sum)

print("bytes of list",sys.getsizeof(li1))