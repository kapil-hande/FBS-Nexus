# find all pairs whose sum equals a given value

nums = [1,2,3,4,5,6]

target= 7

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i] + nums[j] == target:
            print((nums[i], nums[j]))