from functools import reduce 

li = [1,2,3,4,5,6,7,8,9,10]
lqm = lambda x,y : x+y
sum_product=(reduce(lqm,li))
print(sum_product)