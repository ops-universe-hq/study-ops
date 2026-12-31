class Solution:
    def getMarks(self,l,r,rank):
        from bisect import bisect_left
        from itertools import accumulate
        p=list(accumulate(b-a+1 for a,b in zip(l,r)))
        out=[]
        for x in rank:
            i=bisect_left(p,x)
            out.append(r[i]-p[i]+x if i<len(p) else -1)
        return out
