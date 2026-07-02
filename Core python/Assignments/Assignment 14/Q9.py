# find all unique combinations of 3 numbers whose sum equals target

nums = [1,2,3,4,5,6]
target = 10 

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        for k in range(j+1,len(nums)):
            if nums[i] + nums[j] + nums[k] == target:
                print((nums[i], nums[j], nums[k]))