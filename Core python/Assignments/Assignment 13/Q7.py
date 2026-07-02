# remove a given key from a dictionary 

d={'a':10,'b':20,'c':30}

key=input("Enter key to remove: ")

if key in d:
    d.pop(key)
    print("updated dictionary: ",d)
else:
    print("key not found")