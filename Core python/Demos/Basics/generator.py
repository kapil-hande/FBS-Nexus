def square_generator(num):
    for i in range(num):
        yield "Square: {i}: {square}".format(i=i, square=i * i)

def cube_generator(num):
    for i in range(1, num):
        yield "Cube: {i}: {cube}".format(i=i, cube=i * i * i)

for i in square_generator(10):
        print(i)
for i in cube_generator(10):
        print(i)