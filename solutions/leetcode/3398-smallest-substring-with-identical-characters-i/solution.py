class Solution:
    def minLength(self, s, numOps):
        from itertools import groupby
        n = len(s)
        flipped = sum(int(x)!=i%2 for i,x in enumerate(s))
        if min(flipped,n-flipped)<=numOps:
            return 1
        runs = [len(list(g)) for _,g in groupby(s)]
        lo,hi = 2,max(runs)
        while lo<hi:
            m = (lo+hi)//2
            if sum(v//(m+1) for v in runs)<=numOps:
                hi = m
            else:
                lo = m+1
        return lo
