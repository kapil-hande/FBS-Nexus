# 5. create a 3x3 array and access elements.
import numpy as np 

arr = np.arange(1,10).reshape(3,3)

print(arr)
print("second element of first row: ",arr[0,1])
print("Third column of second row: ",arr[1,2])
print("subarray:")
print(arr[:2,1:])