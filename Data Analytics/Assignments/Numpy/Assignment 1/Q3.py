# 3. Mobile phone prices operations 

import numpy as np 

mob = np.array([6999,7500,11999,27899,14999,9999])
print(mob)

# a. create a 1D array
mob = np.array([6999,7500,11999,27899,14999,9999])
print(mob)

# b. Convert array to float type 
mob = mob.astype(float)
print(mob)

# c. Append a New mobile price(13999)
mob = np.append(mob,13999)
print(mob)

# d. reverse the array
print(mob[::-1])

# e. Apply GST of 18%
mob = mob +(mob *0.18)
print(mob)

# f. sort in descending order
print(np.sort(mob)[::-1])

# g. average mobile price 
print("average =",np.mean(mob))

# h. Difference between maximum and minimum price
print("difference =",np.max(mob) - np.min(mob))