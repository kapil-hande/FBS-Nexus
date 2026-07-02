file = open("data.txt","w+")
file.write("hello Mr. Kapil Hande")
print("wriitng into the file")

file = open("data.txt","w+")
data = file.read()
print(data)
print("data reading into the file thank you!")
file.close
