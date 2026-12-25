class Solution:
    def mergeStones(self, stones, k):
        from functools import cache
        n = len(stones)
        if (n-1)%(k-1):
            return -1
        @cache
        def dp(i,j):
            if j-i+1<k:
                return 0
            best = min(dp(i,m)+dp(m+1,j) for m in range(i,j,k-1))
            if (j-i)%(k-1)==0:
                best += sum(stones[i:j+1])
            return best
        return dp(0,n-1)
