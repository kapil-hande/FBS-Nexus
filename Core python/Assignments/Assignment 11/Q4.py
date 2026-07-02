lst = [10, 40, 20, 60, 30]

n = len(lst)

for i in range(n):
    for j in range(0, n-i-1):
        if lst[j] > lst[j+1]:
            lst[j], lst[j+1] = lst[j+1], lst[j]

print("Sorted List:", lst)
print("Second Largest:", lst[-2])
