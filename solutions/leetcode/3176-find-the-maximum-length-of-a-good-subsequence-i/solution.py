class Solution:
    def maximumLength(self, nums, k):
        best = [0]*(k+1)
        ends = {}
        for x in nums:
            dp = ends.setdefault(x,[0]*(k+1))
            for j in range(k,-1,-1):
                dp[j] = 1+max(dp[j],best[j-1] if j else 0)
                best[j] = max(best[j],dp[j])
        return best[k]
