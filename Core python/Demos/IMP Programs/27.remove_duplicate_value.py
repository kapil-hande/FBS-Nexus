li = [1,2,3,4,5,2,5]

result = []

for i in li:
    if i not in result:
        result.append(i)

print(result)        