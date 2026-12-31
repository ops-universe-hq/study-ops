class Solution:
    def maxPair(self, arr):
        best = {}
        ans = 0
        for x in arr:
            d = sum(map(int,str(x)))
            if d in best:
                ans = max(ans,best[d]+x)
            best[d] = max(best.get(d,x),x)
        return ans
