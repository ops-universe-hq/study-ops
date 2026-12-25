class Solution:
    def makeArrayIncreasing(self, arr1, arr2):
        from bisect import bisect_right
        b = sorted(set(arr2))
        dp = {-1:0}
        for a in arr1:
            nxt = {}
            for prev,c in dp.items():
                if a>prev:
                    nxt[a] = min(nxt.get(a,10000),c)
                j = bisect_right(b,prev)
                if j<len(b):
                    nxt[b[j]] = min(nxt.get(b[j],10000),c+1)
            dp = nxt
        return min(dp.values(),default=-1)
