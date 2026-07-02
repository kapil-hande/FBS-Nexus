num = 1
for row in range(10):
    temp = []
    for col in range(10):
        temp.append(num)
        num += 1

if row % 2 == 0:
    temp.reverse()
print(temp)
