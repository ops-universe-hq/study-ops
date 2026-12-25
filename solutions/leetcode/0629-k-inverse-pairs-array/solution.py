class Solution:
    def kInversePairs(self, n, k):
        dp = [1]+[0]*k
        for i in range(1,n+1):
            curr = [0]*(k+1)
            s = 0
            for j in range(min(i*(i-1)//2,k)+1):
                s += dp[j]
                if j>=i:
                    s -= dp[j-i]
                curr[j] = s%1000000007
            dp = curr
        return dp[k]
