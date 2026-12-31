class Solution:
    def longestKSubstr(self,s,k):
        from collections import Counter
        f=Counter()
        l=0
        ans=-1
        for i,c in enumerate(s):
            f[c]+=1
            while len(f)>k:
                x=s[l]
                l+=1
                f[x]-=1
                if not f[x]: del f[x]
            if len(f)==k: ans=max(ans,i-l+1)
        return ans
