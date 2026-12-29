class Solution:
    def minXor(self, nums, k):
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1]^x)
        n = len(nums)
        dp = [0]+[float('inf')]*n
        for count in range(1,k+1):
            nxt = [float('inf')]*(n+1)
            for i in range(count,n+1):
                nxt[i] = min(max(dp[j],prefix[i]^prefix[j]) for j in range(count-1,i))
            dp = nxt
        return dp[n]
