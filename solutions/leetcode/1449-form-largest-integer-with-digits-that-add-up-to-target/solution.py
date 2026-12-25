class Solution:
    def largestNumber(self, cost, target):
        dp = [0]+[-10000]*target
        for i in range(1,target+1):
            dp[i] = max((1+dp[i-c] for c in cost if c<=i),default=-10000)
        if dp[target]<0:
            return '0'
        ans = []
        for d in range(9,0,-1):
            c = cost[d-1]
            while target>=c and dp[target-c]+1==dp[target]:
                ans.append(str(d))
                target -= c
        return ''.join(ans)
