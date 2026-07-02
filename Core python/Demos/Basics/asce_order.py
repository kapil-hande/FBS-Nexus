list = [50,20,30,40,10]

list_ascending = True
for i in range(len(list)-1):
    if list[i] > list[i+1]:
        list_ascending = False
        break
if list_ascending:
    print("The list is in ascending order.")
else:
    print("The list is not in ascending order.")