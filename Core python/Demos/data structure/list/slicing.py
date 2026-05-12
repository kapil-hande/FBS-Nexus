li=[10,20,30,40,50,60,70,80,90,100]

print(li[-3]) # fetch specific record 
print(li[1:4]) # 20, 30, 40, 50 
print(li[-4:-1]) # 70, 80, 90 
print(li[9:2:-2]) # 100, 80, 60, 40
print(li[-1:-8:-2]) # 100, 80, 60, 40
print(li[-1:-11:-1]) # 10, 20, 30, 40, 50, 60, 70, 80, 90, 100

# print(li[0,2]) # error
print(li[::-1]) # negative slicing 
print(li[0::]) # positive slicing 
