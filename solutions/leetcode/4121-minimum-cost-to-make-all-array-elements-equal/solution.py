class Solution:
    def minCost(self, nums):
        n = len(nums)
        start = 0
        best = float('inf')
        for end in range(1,n+1):
            if end == n or nums[end] != nums[start]:
                if start < n-1 and end > 1:
                    best = min(best,(n-end+start)*nums[start])
                start = end
        return best
