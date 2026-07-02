lst = [10,20,30,40,50,60]
m =int(input("Enter the M number: "))
n =int(input("Entyer the N number: "))

for i in lst:
    if i % m == 0 and i % n == 0:
        print(i)
