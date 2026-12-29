class Solution:
    def minimizeCost(self, k, arr):
        dp = [0]*len(arr)
        for i in range(1,len(arr)):
            dp[i] = min(dp[j]+abs(arr[i]-arr[j]) for j in range(max(0,i-k),i))
        return dp[-1]
