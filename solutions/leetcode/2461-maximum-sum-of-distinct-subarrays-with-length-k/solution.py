class Solution:
    def maximumSubarraySum(self, nums, k):
        from collections import Counter
        counts = Counter()
        total = best = 0
        for i,x in enumerate(nums):
            total += x
            counts[x] += 1
            if i>=k:
                old = nums[i-k]
                total -= old
                counts[old] -= 1
                if not counts[old]:
                    del counts[old]
            if len(counts)==k:
                best = max(best,total)
        return best
