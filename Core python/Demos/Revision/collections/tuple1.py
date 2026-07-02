tpl = (10,20,30,40,50,60,70,80,90,100)

for i in range(1,len(tpl)):
    print(tpl)
    print(type(tpl))
    print(id(tpl))

print(tpl.index(100))
print(tpl.count(20))