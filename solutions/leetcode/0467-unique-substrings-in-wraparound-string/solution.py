class Solution:
    def findSubstringInWraproundString(self,s):
        best=[0]*26
        prev=-2
        run=0
        for c in s:
            v=ord(c)-97
            run=run+1 if (v-prev)%26==1 else 1
            best[v]=max(best[v],run)
            prev=v
        return sum(best)
