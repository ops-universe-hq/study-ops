class Solution:
    def countPairs(self, arr, k):
        from collections import Counter
        c = Counter(arr)
        if not k:
            return sum(v>=2 for v in c.values())
        return sum(x+k in c for x in c)
