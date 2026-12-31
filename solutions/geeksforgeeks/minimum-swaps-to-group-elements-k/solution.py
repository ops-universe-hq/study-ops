class Solution:
    def minSwap(self,arr,k):
        w=sum(x<=k for x in arr)
        bad=ans=sum(x>k for x in arr[:w])
        for i in range(w,len(arr)):
            bad+=(arr[i]>k)-(arr[i-w]>k)
            ans=min(ans,bad)
        return ans
