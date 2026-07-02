#3. Second largest element in list

lst = [1, 2, 3, 4, 5]

largest = lst[0]
second = lst[0]

for i in lst:
    if i > largest:
        second = largest
        largest = i

    elif i > second and i < largest:
        second = i

print("Second Largest =", second)
