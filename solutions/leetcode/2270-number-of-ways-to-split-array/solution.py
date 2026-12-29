class Solution:
    def waysToSplitArray(self, nums):
        total = sum(nums)
        left = count = 0
        for x in nums[:-1]:
            left += x
            count += left*2>=total
        return count
