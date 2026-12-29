class Solution:
    def maxNumOfMarkedIndices(self, nums):
        nums.sort()
        i = 0
        for x in nums[(len(nums)+1)//2:]:
            if nums[i]*2<=x:
                i += 1
        return 2*i
