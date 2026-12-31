class Solution:
    def longestSubarrayDivK(self,arr,k):
        f={0:-1}
        s=ans=0
        for i,x in enumerate(arr):
            s=(s+x)%k
            ans=max(ans,i-f.setdefault(s,i))
        return ans
