class Solution:
    def maxSubarraySum(self,arr,k):
        best=cur=sum(arr[:k])
        for i in range(k,len(arr)):
            cur+=arr[i]-arr[i-k]
            best=max(best,cur)
        return best
