class Solution:
    def countAndSay(self, n):
        from itertools import groupby
        s = '1'
        for _ in range(n-1):
            s = ''.join(str(len(list(g)))+c for c,g in groupby(s))
        return s
