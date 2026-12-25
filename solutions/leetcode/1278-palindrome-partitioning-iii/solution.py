class Solution:
    def palindromePartition(self, s, k):
        from functools import cache
        n = len(s)
        @cache
        def cost(i,j):
            return 0 if i>=j else (s[i]!=s[j])+cost(i+1,j-1)
        @cache
        def dp(i,t):
            if t==1:
                return cost(i,n-1)
            return min(cost(i,j)+dp(j+1,t-1) for j in range(i,n-t+1))
        return dp(0,k)
