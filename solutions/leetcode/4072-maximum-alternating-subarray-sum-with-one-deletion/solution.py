class Solution:
    def maxAlternatingSum(self, nums):
        odd = even = skip_odd = skip_even = best = -float('inf')
        for x in nums:
            skip_odd,skip_even = max(odd,skip_even+x),max(even,skip_odd-x)
            odd,even = max(0,even)+x,odd-x
            best = max(best,odd,even,skip_odd,skip_even)
        return best
