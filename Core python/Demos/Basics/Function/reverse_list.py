numbers = [10,20,30,40,50,60,70,80,90,100]

reverse_list = []

i = len(numbers) - 1

while i > 0 :
    reverse_list.append(numbers[i])
    i -= 1

print("original list: ", numbers)
print("reversed list: ",reverse_list)

