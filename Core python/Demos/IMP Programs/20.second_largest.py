num = [10,20,80,70,50,60,]

largest = num[0]
second_largest = num[0]

for i in num:
    if i > largest:
        largest = second_largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i 

print("largest element",largest)
print("second largest element",second_largest)

