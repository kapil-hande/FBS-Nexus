
from functools import reduce

l1 = [1,2,3,4,5,6,7,8,9,10]
kk = lambda x,y : x+y
sum_of_list = reduce(kk, l1)
print("The sum of the list is:", sum_of_list)