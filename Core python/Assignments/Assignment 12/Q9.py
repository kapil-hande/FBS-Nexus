#count words and characters

s=input("Enter a string: ")
char_count = len(s)
word_count = len(s.split())

print("characters:",char_count)
print("words:",word_count)