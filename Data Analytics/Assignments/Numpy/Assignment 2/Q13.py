# 13. create a 4x4 random array and find max,min and mean.
import numpy as np 
arr = np.random.randint(1,100,(4,4))
print(arr)

print("maximum: ",np.max(arr))
print("minimum: ",np.min(arr))
print("mean: ",np.mean(arr))