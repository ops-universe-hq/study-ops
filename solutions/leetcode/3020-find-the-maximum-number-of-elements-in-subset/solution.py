class Solution:
    def maximumLength(self, nums):
        from collections import Counter
        freq = Counter(nums)
        ones = freq.pop(1,0)
        best = max(1,ones if ones%2 else ones-1)
        for v in freq:
            size = 0
            while freq[v]>=2:
                size += 2
                v *= v
            best = max(best,size+(1 if freq[v] else -1))
        return best
