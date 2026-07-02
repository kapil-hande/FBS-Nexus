#check element present and count

lst = [10,20,30,40,50,20]

num = int(input("Enter The Number"))
count = 0

for i in lst:
    if i == num:
        count = count + 1

if count > 0:
    print("element found")
    print("count =",count)
else:
    print("element not found")        
