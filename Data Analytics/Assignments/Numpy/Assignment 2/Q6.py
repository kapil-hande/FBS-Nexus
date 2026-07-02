# 6. create a 1D array of 12 elements and reshape into 3x4.

import numpy as np 

arr = np.arange(1,13)
arr = arr.reshape(3,4)
print(arr)
