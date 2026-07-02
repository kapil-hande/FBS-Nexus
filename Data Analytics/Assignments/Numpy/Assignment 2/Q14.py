# 14. Row-wise and column-wise sums.

import numpy as np 

arr = np.random.randint(1,100,(4,4))
print("Row Sum: ",np.sum(arr,axis=0))
print("column sum: ",np.sum(arr,axis=1))
