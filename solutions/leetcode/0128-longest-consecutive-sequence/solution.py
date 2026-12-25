class Solution:
    def longestConsecutive(self, nums):
        seen = set(nums)
        best = 0
        for x in seen:
            if x-1 not in seen:
                end = x+1
                while end in seen:
                    end += 1
                best = max(best, end-x)
        return best
