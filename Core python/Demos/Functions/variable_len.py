""" 
variable length argument / parameter
# 1. to pass multiple values to function 
# 2. mention *(asterisk) before parameter name in function definition 
# 3. store all passed value in tuple.
# 4. to get individual values use for loop.
 """
def add(*numbers):
    sum=0
    for i in numbers:
        sum+=i
    return sum
res= add(10,20,30,40)
print(res)    
