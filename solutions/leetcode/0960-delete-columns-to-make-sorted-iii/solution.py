class Solution:
    def minDeletionSize(self, strs):
        cols = list(zip(*strs))
        dp = [1]*len(cols)
        for i,c in enumerate(cols):
            for j in range(i):
                if all(a<=b for a,b in zip(cols[j],c)):
                    dp[i] = max(dp[i],dp[j]+1)
        return len(cols)-max(dp)
