# 7. reshape a 3x3 matrix into 1D.
import numpy as np

arr = np.arange(1,10).reshape(3,3)

print(arr.reshape(-1))