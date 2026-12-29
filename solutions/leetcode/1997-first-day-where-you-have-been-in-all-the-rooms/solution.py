class Solution:
    def firstDayBeenInAllRooms(self, nextVisit):
        dp = [0]*len(nextVisit)
        for i in range(len(dp)-1):
            dp[i+1] = (2*dp[i]-dp[nextVisit[i]]+2)%1000000007
        return dp[-1]
