class Solution:
    def getAverages(self, nums, k):
        width = 2*k+1
        ans = [-1]*len(nums)
        total = 0
        for i,v in enumerate(nums):
            total += v
            if i>=width:
                total -= nums[i-width]
            if i>=width-1:
                ans[i-k] = total//width
        return ans
