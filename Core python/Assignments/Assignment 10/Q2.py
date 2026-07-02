#2. Maximum and Minimum element in list

li = [1, 2, 3, 4, 5]
max = li[0]
min = li[0]

for i in li:
    if i > max :
        max = i

    if i < min :
        min = i

print("maximum",max)
print("minimum",min)            

