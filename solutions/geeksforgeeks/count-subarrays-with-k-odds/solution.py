class Solution:
    def countSubarrays(self,arr,k):
        from collections import Counter
        f=Counter({0:1})
        ans=t=0
        for x in arr:
            t+=x&1
            ans+=f[t-k]
            f[t]+=1
        return ans
