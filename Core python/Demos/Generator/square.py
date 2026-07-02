num = int (input("Enter a number: "))

def generate_squares(n):
    for i in range(n):
        yield i ** 2

for square in generate_squares(num):
    print(square)
    

