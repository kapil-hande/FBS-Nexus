# minimum number of notes 

amt = int(input("Enter amount : "))

# calculate number of 500 notes
n500 = amt // 500
amt = amt % 500

# calculate number of 200 notes
n200 = amt // 200
amt = amt % 200

# calculate number of 100 notes
n100 = amt // 100
amt = amt % 100

# calculate number of 50 notes 
n50 = amt // 50
amt = amt % 50

# calculate number of 20 notes 
n20 = amt // 20
amt = amt % 20

# calculate number of 10 notes 
n10 =  amt // 10
amt = amt % 10

# calculate number of 5 notes 
n5 = amt // 5
amt = amt % 5

# remaining amount will be 1 rupee notes 
n1 = amt

# display the output
print("500 notes : ",n500)
print("200 notes : ",n200)
print("100 notes : ",n100)
print("50 notes  : ",n50)
print("20 notes  : ",n20)
print("10 notes  : ",n10)
print("5 notes   : ",n5)
print("1 notes : ",n1)