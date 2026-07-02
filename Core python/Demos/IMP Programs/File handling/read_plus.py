file = open("data.txt","r+")
data = file.read()
print(data)
print("file reads sucessfully!")

file = open("data.txt","r+")
file.write("Reads and writes to the file.")
print("data written sucessfully!")
file.close()