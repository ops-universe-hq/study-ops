class Solution:
    def findLUSlength(self, strs: list[str]) -> int:
        def subseq(a,b):
            it=iter(b)
            return all(any(c==x for x in it) for c in a)
        ans=-1
        for i,s in enumerate(strs):
            if all(i==j or not subseq(s,t) for j,t in enumerate(strs)):
                ans=max(ans,len(s))
        return ans
