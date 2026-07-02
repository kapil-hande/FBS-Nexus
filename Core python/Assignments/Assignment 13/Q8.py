# count frequency of words appearing in a words appearing in a string using dictionary.

text=input("Enter a sentence: ")
words = text.split()

freq={}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print("word frquency")
print(freq)        