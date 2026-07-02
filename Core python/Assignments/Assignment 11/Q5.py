words = ["apple", "banana", "cherry", "date", "elderberry"]
words.sort(key=lambda x: len(x))
print("Sorted words by length:", words)