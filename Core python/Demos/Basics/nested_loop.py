total = 0
for i in range(1, 4):
    for j in range(1, 4):
        total += i * j
        print(f"i: {i}, j: {j}, current total: {total}")
print(f"Total: {total}")
