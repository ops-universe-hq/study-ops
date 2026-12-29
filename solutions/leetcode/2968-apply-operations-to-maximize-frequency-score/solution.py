class Solution:
    def maxFrequencyScore(self, nums, k):
        nums.sort()
        i = total = best = 0
        for j,x in enumerate(nums):
            total += x-nums[(i+j)//2]
            while total>k:
                total -= nums[(i+j+1)//2]-nums[i]
                i += 1
            best = max(best,j-i+1)
        return best
