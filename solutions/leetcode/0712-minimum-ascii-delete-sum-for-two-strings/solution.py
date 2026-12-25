class Solution:
    def minimumDeleteSum(self,s1,s2):
        from itertools import accumulate
        dp=[0]+list(accumulate(map(ord,s2)))
        for x in map(ord,s1):
            r=[dp[0]+x]
            for i,y in enumerate(map(ord,s2),1):
                r.append(dp[i-1] if x==y else min(dp[i]+x,r[-1]+y))
            dp=r
        return dp[-1]
