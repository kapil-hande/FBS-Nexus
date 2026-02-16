# take input from user
hrs=int(input("enter your hrs : "))
min=int(input("enter your min : "))
sec=int(input("enter your sec : "))

# calculate total second 
total_second = (hrs * 3600) + (min * 60) + sec 

# display output
print("total second : ", total_second)