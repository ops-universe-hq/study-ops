class Solution:
    def countSubarray(self,arr):
        from collections import Counter
        f=Counter({0:1})
        s=ans=0
        for x in arr:
            s+=2*x-1
            ans+=f[s]
            f[s]+=1
        return ans
