class Solution:
    def countMinReversals(self,s):
        if len(s)%2: return -1
        d=ans=0
        for c in s:
            if c=='{': d+=1
            elif d: d-=1
            else:
                ans+=1
                d=1
        return ans+d//2
