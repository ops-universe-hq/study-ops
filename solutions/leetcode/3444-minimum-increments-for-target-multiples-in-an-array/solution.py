class Solution:
    def minimumIncrements(self, nums, target):
        from math import lcm
        n = 1<<len(target)
        div = [1]*n
        for s in range(1,n):
            j = s.bit_length()-1
            div[s] = lcm(div[s^(1<<j)],target[j])
        dp = [0]+[float('inf')]*(n-1)
        for x in nums:
            cost = [(-x)%v for v in div]
            for s in range(n-1,0,-1):
                t = s
                while t:
                    dp[s] = min(dp[s],dp[s^t]+cost[t])
                    t = (t-1)&s
        return dp[-1]
