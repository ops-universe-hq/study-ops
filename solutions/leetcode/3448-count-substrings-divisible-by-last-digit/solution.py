class Solution:
    def countSubstrings(self, s):
        ans = 0
        digits = list(map(int,s))
        for d in range(1,10):
            dp = [0]*d
            for x in digits:
                nxt = [0]*d
                nxt[x%d] = 1
                for i,v in enumerate(dp):
                    nxt[(10*i+x)%d] += v
                dp = nxt
                if x==d:
                    ans += dp[0]
        return ans
