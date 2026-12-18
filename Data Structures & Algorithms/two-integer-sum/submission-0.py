class Solution:
    def twoSum(self, nums,target):
        seen = {}
        for i in range(len(nums)):
            need = target - nums[i] # target = 4+3
            if need in seen:
                return [seen[need],i]
            seen[nums[i]] = i


