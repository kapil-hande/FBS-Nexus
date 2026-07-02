import pickle

# Example usage
data =[10,20,30,40,50]
# data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
with open('data.pkl', 'wb') as f:
    pickle.dump(data, f)
    # f.close()

# with open('data.pkl', 'rb') as f:
#     loaded_data = pickle.load(f)
# print(loaded_data)