#1. Denoted by {}
s1={10,20,30}

print(type(s1))

#2. heterogenous
s1={10,12.54,"kapil",'BCA'}
print(s1)

#3. unordered 
s1={10,12.54,"kapil",'BCA'}
print("unordered",s1)

#4. mutable 
s1.add(40)
print(s1)

#5. not editable 
# s1[0]=50 #'set' object does not support item assignment


# Mutable -> unhashable 
# immutbale -> hashable 