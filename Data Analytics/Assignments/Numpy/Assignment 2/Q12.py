# 12. Add 1D array to 2D array (broadcasting)

import numpy as np 

arr2d = np.array([[1,2,3],[4,5,6],[7,8,9]])

arr1d = np.array([10,20,30])

print(arr2d + arr1d)