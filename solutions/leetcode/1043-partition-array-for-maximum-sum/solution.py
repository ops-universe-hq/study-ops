class Solution:
    def maxSumAfterPartitioning(self,arr,k):
        d=[0]
        for i in range(1,len(arr)+1):
            best=high=0
            for j in range(1,min(k,i)+1):
                high=max(high,arr[i-j])
                best=max(best,d[i-j]+high*j)
            d.append(best)
        return d[-1]
