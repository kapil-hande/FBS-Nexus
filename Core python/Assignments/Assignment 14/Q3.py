# find unique words and their frequency 

strings =["python is easy", "python is powerful"]

words =" ".join(strings).split()
unique_words= set(words)

for word in unique_words:
    print(word,words.count(word))