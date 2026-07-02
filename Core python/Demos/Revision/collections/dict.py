dictionary = {"name":"kapil","age":21,"address":"pune"}
dictionary.update({"graduation":"BCA"})
for key , value in dictionary.items():
    print(f"{key} : {value}")