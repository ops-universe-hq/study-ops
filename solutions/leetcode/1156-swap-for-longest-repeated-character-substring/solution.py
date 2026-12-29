class Solution:
    def maxRepOpt1(self,text):
        from itertools import groupby
        from collections import Counter
        counts=Counter(text)
        runs=[(c,len(list(g))) for c,g in groupby(text)]
        best=0
        for i,(c,n) in enumerate(runs):
            if i>=2 and runs[i-1][1]==1 and runs[i-2][0]==c:
                n+=runs[i-2][1]
            best=max(best,min(n+1,counts[c]))
        return best
