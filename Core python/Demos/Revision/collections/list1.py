li = [10,20,30,40,50,60,70,80,90,100]

for i in range(1,len(li)):
    print(type(li))
    print("list address: ",id(li))
    print("value address",id(li[3]))

li[3] = 200

print("updated value address is: ",id(li[3]))