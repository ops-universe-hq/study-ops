class Solution:
    def countStableSubsequences(self,nums):
        a,b=[0,0],[0,0]
        mod=10**9+7
        for x in nums:
            i=x%2
            b[i]=(b[i]+a[i])%mod
            a[i]=(a[i]+1+a[1-i]+b[1-i])%mod
        return (sum(a)+sum(b))%mod
