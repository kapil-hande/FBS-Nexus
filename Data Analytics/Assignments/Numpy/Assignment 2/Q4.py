# 4. create a 5x4 random array and find shape and size.

import numpy as np 

arr = np.random.randint(1,101,(5,4))
print(arr)

print("shape: ",arr.shape)
print("size: ",arr.size)