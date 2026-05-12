#map(function,iterable)

data = [1,2,3,4,5,6,7,8,9,10]

#method1
sq=lambda x : x** 2

res=list(map(sq,data))

#for iterating elements from iterable (object)
for i in res:
    print(i)