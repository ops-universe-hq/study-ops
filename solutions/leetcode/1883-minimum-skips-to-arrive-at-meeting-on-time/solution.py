class Solution:
    def minSkips(self, dist, speed, hoursBefore):
        n = len(dist)
        limit = hoursBefore*speed
        if sum(dist)>limit:
            return -1
        dp = [0]+[limit+1]*n
        for i,d in enumerate(dist[:-1]):
            for j in range(i+1,-1,-1):
                a = (dp[j]+d+speed-1)//speed*speed
                dp[j] = min(a,dp[j-1]+d) if j else a
        return next(i for i,t in enumerate(dp) if t+dist[-1]<=limit)
