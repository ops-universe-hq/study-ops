class Solution:
    def maxEqualAdjacentPairs(self, nums):
        from collections import Counter
        equal = 0
        counts = Counter()
        for x,y in zip(nums,nums[1:]):
            if x == y:
                equal += 1
            else:
                counts[min(x,y),max(x,y)] += 1
        return equal+max(counts.values(),default=0)
