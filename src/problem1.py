nums = [2, 7, 11, 15]
target = 9

size = len(nums)

for index in range(size-1):
    for index2 in range(index+1,size):
        if(nums[index]+nums[index2] == target):
            result = [index,index2]
            break

print(result)