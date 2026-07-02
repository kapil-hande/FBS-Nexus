# find larger string without built-in functions

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

len1 = 0
for ch in s1:
    len1 += 1

len2 = 0
for ch in s2:
    len2 += 1

if len1 > len2:
    print("larger string:",s1)
elif len2 > len1:
    print("larger string:",s2)
else:
    print("both strings have equal length")    
