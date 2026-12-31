class Solution:
    def getTwinCount(self, arr):
        from collections import Counter
        return sum(v//2*2 for v in Counter(arr).values())
