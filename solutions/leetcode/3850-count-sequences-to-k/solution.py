class Solution:
    def countSequences(self,nums,k):
        from fractions import Fraction
        dp=Counter({Fraction(1):1})
        for x in nums:
            nxt=dp.copy()
            for a,c in dp.items():
                nxt[a*x]+=c
                nxt[a/x]+=c
            dp=nxt
        return dp[k]
