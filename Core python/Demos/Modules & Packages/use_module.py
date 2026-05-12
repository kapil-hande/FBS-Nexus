x=10 
y=20

# method 1: 
import my_module

# print(my_module.addition(x, y))

# method 2:
# from my_module import *
# print(addition(x, y))

# method 3:
# from my_module import addition, multiplication
# print(addition(x, y))
# print(multiplication(x, y))

# method 4: alias name
# from my_module import addition as add, multiplication as mul
# print(add(x, y))
# print(mul(x, y))

print(my_module.main())