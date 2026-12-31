class Solution:
    def getCount(self, s, k):
        from itertools import groupby
        from collections import Counter
        return sum(v==k for v in Counter(c for c,_ in groupby(s)).values())
