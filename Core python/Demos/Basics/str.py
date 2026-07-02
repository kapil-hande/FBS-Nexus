sentence = "My name is Kapil"

lst = sentence.split()

for i in range(lst.count("My")):
    print(lst[3].capitalize(), lst[2], lst[0].lower(), lst[1].lower())