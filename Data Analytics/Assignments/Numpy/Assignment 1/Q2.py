# 2. replace odd numbers by -1 in the array created by using random.randint(1,50,20)

import numpy as np 

arr = np.random.randint(1,50,20)
print("Original Array: ",arr)

arr[arr % 2 != 0] = -1
print("Modified Array: ",arr)