class Solution:
    def findShortestSubArray(self, nums):
        from collections import Counter
        counts = Counter(nums)
        degree = max(counts.values())
        first, last = {}, {}
        for i, x in enumerate(nums):
            first.setdefault(x, i)
            last[x] = i
        return min(last[x]-first[x]+1 for x in counts if counts[x] == degree)
