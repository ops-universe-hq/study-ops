class Solution:
    def solveQueries(self,s,queries):
        from collections import defaultdict
        from bisect import bisect_left
        pos=defaultdict(list)
        for i,c in enumerate(s,1): pos[c].append(i)
        for a in pos.values(): a.append(len(s)+1)
        return [sum(a[bisect_left(a,l)]<=r for a in pos.values()) for l,r in queries]
