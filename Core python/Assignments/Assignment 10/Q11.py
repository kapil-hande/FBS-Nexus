#Remove all occurences given element 

lst = [1,2,3,4,5,6,2,4] 
num = int(input("Enter element to remove: "))
new_list = []

for i in lst:
    if i != num:
        new_list.append(i)
print(new_list)        