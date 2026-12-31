class Solution:
    def maxFrequency(self,arr,k):
        arr.sort()
        l=total=best=0
        for i,x in enumerate(arr):
            total+=x
            while x*(i-l+1)>total+k:
                total-=arr[l]
                l+=1
            best=max(best,i-l+1)
        return best
