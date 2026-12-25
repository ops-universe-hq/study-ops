class Solution:
    def strangePrinter(self, s):
        from functools import cache
        from itertools import groupby
        s = ''.join(c for c,g in groupby(s))
        @cache
        def dp(i,j):
            if i>j:
                return 0
            ans = 1+dp(i+1,j)
            for k in range(i+1,j+1):
                if s[i]==s[k]:
                    ans = min(ans,dp(i+1,k-1)+dp(k,j))
            return ans
        return dp(0,len(s)-1)
