class Solution:
    def modify(self, N):
        from itertools import groupby
        return int(''.join(c for c,_ in groupby(str(N))))
