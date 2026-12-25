class Solution:
    def numOfSubarrays(self, arr, k, threshold):
        s=ans=0
        for i,x in enumerate(arr):
            s+=x
            if i>=k: s-=arr[i-k]
            if i>=k-1 and s>=threshold*k: ans+=1
        return ans
