class Solution:
    def minimumWhiteTiles(self, floor: str, numCarpets: int, carpetLen: int) -> int:
        from functools import cache
        n=len(floor)
        @cache
        def dp(i,k):
            if i>=n:return 0
            if k==0:return floor[i:].count('1')
            return min((floor[i]=='1')+dp(i+1,k),dp(i+carpetLen,k-1))
        return dp(0,numCarpets)
