class Solution:
    def countGoodRotations(self, nums):
        h = len(nums)//2
        total = sum(nums)
        window = sum(nums[:h])
        count = 0
        for i in range(h):
            count += 2*window != total
            window += nums[i+h]-nums[i]
        return count
