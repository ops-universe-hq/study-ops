class Solution:
    def maxScore(self, nums):
        total = count = 0
        for x in sorted(nums,reverse=True):
            total += x
            if total<=0:
                break
            count += 1
        return count
