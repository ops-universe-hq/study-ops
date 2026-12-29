class Solution:
    def bestTeamScore(self,scores,ages):
        players=sorted(zip(ages,scores))
        dp=[]
        for i,(_,x) in enumerate(players):
            dp.append(x+max((dp[j] for j in range(i) if players[j][1]<=x),default=0))
        return max(dp)
