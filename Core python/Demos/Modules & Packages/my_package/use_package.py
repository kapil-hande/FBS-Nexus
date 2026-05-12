# method 1
from my_package import my_module
print(my_module.addition(10, 20))

# method 2
from my_package.module import *
print(addition(10, 20))

# method 3
from my_package.module import addition, multiplication
print(multiplication(10, 20))

# method 4
from my_package.module import addition as add, multiplication as mul
print(add(10, 20))