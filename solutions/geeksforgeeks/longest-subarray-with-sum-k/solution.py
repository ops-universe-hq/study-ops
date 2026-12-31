class Solution:
    def longestSubarray(self,arr,k):
        f={0:-1}
        s=ans=0
        for i,x in enumerate(arr):
            s+=x
            ans=max(ans,i-f.get(s-k,i))
            f.setdefault(s,i)
        return ans
