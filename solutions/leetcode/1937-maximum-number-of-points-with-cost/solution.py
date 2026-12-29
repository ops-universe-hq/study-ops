class Solution:
    def maxPoints(self, points):
        dp = points[0][:]
        for row in points[1:]:
            for j in range(1, len(dp)):
                dp[j] = max(dp[j], dp[j-1]-1)
            for j in range(len(dp)-2,-1,-1):
                dp[j] = max(dp[j], dp[j+1]-1)
            dp = [a+b for a,b in zip(dp,row)]
        return max(dp)
