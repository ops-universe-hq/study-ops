class Solution:
    def longestUniqueSubstr(self,s):
        last={}
        l=ans=0
        for i,c in enumerate(s):
            l=max(l,last.get(c,-1)+1)
            last[c]=i
            ans=max(ans,i-l+1)
        return ans
