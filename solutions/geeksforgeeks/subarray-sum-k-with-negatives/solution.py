class Solution:
    def subArraySum(self,arr,k):
        first={0:0}
        s=0
        ans=[len(arr),len(arr)]
        for i,x in enumerate(arr):
            s+=x
            if s-k in first: ans=min(ans,[first[s-k],i])
            first.setdefault(s,i+1)
        return ans if ans[0]<len(arr) else [-1,-1]
