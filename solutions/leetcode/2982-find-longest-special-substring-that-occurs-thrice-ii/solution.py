class Solution:
    def maximumLength(self, s):
        from itertools import groupby
        from collections import defaultdict
        runs = defaultdict(list)
        for c,g in groupby(s):
            runs[c].append(sum(1 for _ in g))
        best = 0
        for lengths in runs.values():
            a,b,c = (sorted(lengths,reverse=True)+[0,0])[:3]
            best = max(best,a-2,min(a-1,b),c)
        return best or -1
