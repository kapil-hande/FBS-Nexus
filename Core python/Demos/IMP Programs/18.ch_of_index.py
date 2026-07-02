s = input("Enter a string: ")
ch = input("Enter a character to find: ")

for i in range(len(s)):
    if s[i] == ch:
        print("Character found at index:", i)
else:
    print("Character not found")