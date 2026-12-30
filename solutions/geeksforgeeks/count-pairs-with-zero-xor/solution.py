class Solution:
    def countPairs(self, arr):
        from collections import Counter
        return sum(c*(c-1)//2 for c in Counter(arr).values())
