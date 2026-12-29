class Solution:
    def countBadPairs(self, nums):
        counts = {}
        total = 0
        for i,x in enumerate(nums):
            good = counts.get(x-i,0)
            total += i-good
            counts[x-i] = good+1
        return total
