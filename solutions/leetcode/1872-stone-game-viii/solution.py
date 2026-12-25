class Solution:
    def stoneGameVIII(self, stones):
        from itertools import accumulate
        p = list(accumulate(stones))
        best = p[-1]
        for x in p[-2:0:-1]:
            best = max(best,x-best)
        return best
