def demo():
    yield "A"
    yield "B"
    yield "C"

g = demo()

for value in g:
    print(value)