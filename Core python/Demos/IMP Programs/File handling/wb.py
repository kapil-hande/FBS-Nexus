import pickle
dic = {"Name":"kapil","Age":21,"City":"Pune"}

file = open("data.pkl","wb")
pickle.dump(dic,file)
print("Binary data written!")
file.close
