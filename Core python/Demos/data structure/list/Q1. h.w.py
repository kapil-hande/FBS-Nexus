# write a program to create list according to user 

# create empty list 
my_list=[]

# number of element
n=int(input("Enter a number of elements: "))

# take input 
for i in range(n): # range of elements 
    element=eval(input("Enter a elements: "))
    
    my_list.append(element) # iterable element into list

#print element    
print("my list is :", my_list)    

