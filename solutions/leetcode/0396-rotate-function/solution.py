class Solution:
    def maxRotateFunction(self,nums):
        total=sum(nums)
        best=f=sum(i*x for i,x in enumerate(nums))
        for x in reversed(nums):
            f+=total-len(nums)*x
            best=max(best,f)
        return best
