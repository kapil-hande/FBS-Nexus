#replace every blank space with hyphen 

s=input("Enter a string: ")
result = ""
for ch in s:
    if ch ==" ":
        result +="-"
    else:
        result += ch
print("result:",result)