class Solution:
    def numWays(self, words, target):
        from collections import Counter
        dp = [1]+[0]*len(target)
        for i,col in enumerate(zip(*words)):
            c = Counter(col)
            for j in range(min(i+1,len(target)),0,-1):
                dp[j] = (dp[j]+dp[j-1]*c[target[j-1]])%1000000007
        return dp[-1]
