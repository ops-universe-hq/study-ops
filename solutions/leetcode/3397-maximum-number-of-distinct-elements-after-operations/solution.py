class Solution:
    def maxDistinctElements(self, nums, k):
        prev = float('-inf')
        count = 0
        for x in sorted(nums):
            y = max(prev+1,x-k)
            if y<=x+k:
                prev = y
                count += 1
        return count
