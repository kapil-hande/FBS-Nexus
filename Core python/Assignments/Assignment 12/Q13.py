# count digits and letters

s=input("Enter a string: ")
digit = 0
letters = 0

for ch in s:
    if ch.isdigit():
        digit += 1
    elif ch.isalpha():
        letters += 1
    else:
        print("Both are equals")

print("letters:",letters)
print("digits:",digit)        