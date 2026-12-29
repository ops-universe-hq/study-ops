class Solution:
    def minArraySum(self, nums, k):
        best = {0:0}
        total = 0
        for x in nums:
            total += x
            r = total%k
            total = min(total,best.get(r,total))
            best[r] = total
        return total
