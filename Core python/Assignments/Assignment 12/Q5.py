# count vowels in a string 

s = input("Enter a string: ")
count = 0

for ch in s.lower():
    if ch in "aeiou":
        count = count + 1
print("vowels",count)    