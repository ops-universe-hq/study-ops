class Solution:
    def maximumTripletValue(self, nums):
        peak = diff = best = 0
        for x in nums:
            best = max(best,diff*x)
            diff = max(diff,peak-x)
            peak = max(peak,x)
        return best
