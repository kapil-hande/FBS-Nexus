num = int(input("Enter a number: "))

def demo():
    for i in range(num+1):
        yield i 

for value in demo():
    print(value)        