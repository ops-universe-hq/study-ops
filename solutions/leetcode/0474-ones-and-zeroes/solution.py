class Solution:
    def findMaxForm(self,strs,m,n):
        dp=[[0]*(n+1) for _ in range(m+1)]
        for s in strs:
            a,b=s.count('0'),s.count('1')
            for i in range(m,a-1,-1):
                for j in range(n,b-1,-1):
                    dp[i][j]=max(dp[i][j],1+dp[i-a][j-b])
        return dp[m][n]
