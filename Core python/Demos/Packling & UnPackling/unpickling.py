import pickle

# Example usage
with open('data.pkl', 'rb') as f:
    loaded_data = pickle.load(f)
print(loaded_data)
f.close()