num = [10,20,50,30,40,80,70,90,100]

target = int(input("Enter the Element: "))

for i in range(len(num)):
    if num[i] == target:
        print("Element is found at index",i)
        break
else:
    print("Element is not found")
            