x=10
y=10
z=20
li1=[10,20,30]
li2=[10,20,30]

#1. is 
print(x is y)

# print(x is z)

print(li1 is li2)

print(id(f"x address {x}"))
print(id(f"y address {y}"))
print(id(f"z address {z}"))
print(id(f"list 1 address {li1}"))
print(id(f"list 2 address {li2}"))
print(id(f"li1{[0]}"))