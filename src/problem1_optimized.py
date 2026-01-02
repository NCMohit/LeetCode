nums = [2, 7, 11, 15]
target = 9

hashmap = {}
for i in range(len(nums)):
    complement = target - nums[i]
    if complement in hashmap:
        result = [i, hashmap[complement]]
    hashmap[nums[i]] = i

print(result)