class Solution:
    def kConcatenationMaxSum(self, arr, k):
        best=cur=0
        for _ in range(min(2,k)):
            for x in arr:
                cur=max(0,cur+x)
                best=max(best,cur)
        extra=max(0,k-2)*max(0,sum(arr))
        return (best+extra)%1000000007
