# Remove the Nth index character

s=input("Enter the string: ")
n=int(input("Enter the index to remove: "))

result=""
for i in range(len(s)):
    if i != n:
        result += s[i]

print("result",result)        
