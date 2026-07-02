# check if two strings are anagrams.

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if sorted(s1) == sorted(s2):
    print("anagram")
else:
    print("not anagram")