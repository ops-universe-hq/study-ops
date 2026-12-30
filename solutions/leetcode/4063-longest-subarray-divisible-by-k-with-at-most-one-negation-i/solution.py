class Solution:
    def longestSubarray(self, nums, k):
        best = 0
        for i in range(len(nums)):
            if len(nums)-i <= best:
                break
            changes = {0}
            total = 0
            for j in range(i,len(nums)):
                total += nums[j]
                changes.add(2*nums[j]%k)
                if total%k in changes:
                    best = max(best,j-i+1)
        return best
