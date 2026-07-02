li = [1,2,3,4,5,6,7,8,9,10]
lam = lambda x: x % 2 == 0
even =list(filter(lam,li))
print(even)