class Solution:
    def longestSubstr(self,s,k):
        from collections import Counter
        f=Counter()
        best=width=0
        for i,c in enumerate(s):
            f[c]+=1
            best=max(best,f[c])
            if width<best+k:
                width+=1
            else:
                f[s[i-width]]-=1
        return width
