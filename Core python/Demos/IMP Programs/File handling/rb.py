import pickle

file = open("data.pkl","rb")

results = pickle.load(file)
print(results)
print("data reads binary")
file.close()