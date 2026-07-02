str = "welcome to python programming"
char = input("Enter the character of string.")

for i in range(len(str)):
    if str[i] == char:
        print("The character is found at index", i)
        break
       
    else:
        print("The character is not found in the string.")