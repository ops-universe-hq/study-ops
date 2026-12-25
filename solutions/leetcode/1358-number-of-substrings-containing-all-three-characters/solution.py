class Solution:
    def numberOfSubstrings(self, s):
        last=dict.fromkeys('abc',-1)
        ans=0
        for i,c in enumerate(s):
            last[c]=i
            ans+=min(last.values())+1
        return ans
