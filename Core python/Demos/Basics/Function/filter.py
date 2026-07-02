filt = [1,2,3,4,5,6,7,8,9,10]

fun = lambda x: x%2==0
filtered_list = list(filter(fun, filt))
print("The even values of the list are:", filtered_list)