class Solution:
    def numberOfArrays(self, s, k):
        n = len(s)
        dp = [1]+[0]*n
        for i,c in enumerate(s):
            if c=='0':
                continue
            v = 0
            for j in range(i,n):
                v = 10*v+int(s[j])
                if v>k:
                    break
                dp[j+1] = (dp[j+1]+dp[i])%1000000007
        return dp[n]
