class Solution:
    def new21Game(self,n,k,maxPts):
        if not k or n>=k+maxPts-1: return 1.0
        dp=[1.0]
        window=1.0
        for i in range(1,n+1):
            dp.append(window/maxPts)
            if i<k: window+=dp[i]
            if i>=maxPts: window-=dp[i-maxPts]
        return sum(dp[k:])
