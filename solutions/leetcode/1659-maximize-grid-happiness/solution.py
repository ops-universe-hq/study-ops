class Solution:
    def getMaxGridHappiness(self, m, n, introvertsCount, extrovertsCount):
        from functools import cache
        m,n = max(m,n),min(m,n)
        score = ((0,0,0),(0,-60,-10),(0,-10,40))
        high = 3**(n-1)
        @cache
        def dp(i,a,b,mask):
            if i==m*n or a+b==0:
                return 0
            up = mask//high
            left = mask%3 if i%n else 0
            nxt = (mask%high)*3
            best = dp(i+1,a,b,nxt)
            if a:
                v = 120+score[1][up]+score[1][left]
                best = max(best,v+dp(i+1,a-1,b,nxt+1))
            if b:
                v = 40+score[2][up]+score[2][left]
                best = max(best,v+dp(i+1,a,b-1,nxt+2))
            return best
        return dp(0,introvertsCount,extrovertsCount,0)
