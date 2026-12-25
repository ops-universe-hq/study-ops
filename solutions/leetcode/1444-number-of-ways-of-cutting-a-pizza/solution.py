class Solution:
    def ways(self, pizza, k):
        from functools import cache
        m,n = len(pizza),len(pizza[0])
        p = [[0]*(n+1) for _ in range(m+1)]
        for i in reversed(range(m)):
            for j in reversed(range(n)):
                p[i][j] = p[i+1][j]+p[i][j+1]-p[i+1][j+1]+(pizza[i][j]=='A')
        @cache
        def dp(i,j,t):
            if p[i][j]<t:
                return 0
            if t==1:
                return 1
            ans = sum(dp(x,j,t-1) for x in range(i+1,m) if p[x][j]<p[i][j])
            ans += sum(dp(i,y,t-1) for y in range(j+1,n) if p[i][y]<p[i][j])
            return ans%1000000007
        return dp(0,0,k)
