class Solution:
    def numberWays(self, hats):
        n = len(hats)
        dp = [1]+[0]*((1<<n)-1)
        for h in range(1,41):
            bits = [1<<i for i,row in enumerate(hats) if h in row]
            for mask in reversed(range(1<<n)):
                for b in bits:
                    if b&mask:
                        dp[mask] = (dp[mask]+dp[mask^b])%1000000007
        return dp[-1]
