# find the longest common prefix of all string 

string = ["folwer","flow","hight"]
prefix = string [0]

for s in string [1:]:
    while not s.startswith(prefix):
        prefix = prefix [:-1]

print("longest common prefix: ",prefix)        
