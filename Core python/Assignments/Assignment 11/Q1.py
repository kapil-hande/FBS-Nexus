nums = [10,15,22,33,40,51]

even = []
odd = []

for i in nums:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even list:", even)
print("odd list:", odd)