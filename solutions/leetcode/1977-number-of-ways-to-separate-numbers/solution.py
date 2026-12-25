class Solution:
    def numberOfCombinations(self, num):
        from array import array
        if num[0]=='0':
            return 0
        n = len(num)
        mod = 1000000007
        dp = [array('I',[0])*(i+1) for i in range(n+1)]
        for i in range(1,n+1):
            row = dp[i]
            total = 0
            for k in range(1,i):
                j = i-k
                if num[j]!='0':
                    if j<k:
                        total += dp[j][j]
                    elif num[j-k:j]<=num[j:i]:
                        total += dp[j][k]
                    else:
                        total += dp[j][k-1]
                    total %= mod
                row[k] = total
            row[i] = (total+1)%mod
        return dp[n][n]
