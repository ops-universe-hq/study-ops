class Solution:
    def minSpaceWastedKResizing(self, nums, k):
        n = len(nums)
        costs = [[] for _ in nums]
        for i in range(n):
            peak = 0
            for j in range(i,n):
                peak = max(peak, nums[j])
                costs[i].append(peak*(j-i+1))
        dp = [0]+[float('inf')]*n
        for groups in range(1,k+2):
            nxt = [float('inf')]*(n+1)
            for j in range(groups,n+1):
                nxt[j] = min(dp[i]+costs[i][j-i-1] for i in range(groups-1,j))
            dp = nxt
        return dp[n]-sum(nums)
