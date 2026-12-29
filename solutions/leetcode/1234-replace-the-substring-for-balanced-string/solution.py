class Solution:
    def balancedString(self,s):
        from collections import Counter
        c=Counter(s)
        n=len(s)
        if max(c.values())==n//4: return 0
        l=0
        best=n
        for r,x in enumerate(s):
            c[x]-=1
            while max(c.values())<=n//4:
                best=min(best,r-l+1)
                c[s[l]]+=1
                l+=1
        return best
