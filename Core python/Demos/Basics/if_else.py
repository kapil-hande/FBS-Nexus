nums = [3,7,2,9,4]
result = []
for num in nums:
    if num % 2 == 0:
        result.append(num * 2)
    else:
        result.append(num - 1) # 3 - 1 = 2, 7 - 1 = 6, 9 - 1 = 8, 4 * 2 = 8
print(result)