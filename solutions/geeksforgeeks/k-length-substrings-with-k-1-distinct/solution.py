class Solution:
    def substrCount(self,s,k):
        from collections import Counter
        f=Counter()
        ans=0
        for i,c in enumerate(s):
            f[c]+=1
            if i>=k:
                x=s[i-k]
                f[x]-=1
                if not f[x]: del f[x]
            ans+=i>=k-1 and len(f)==k-1
        return ans
