class Solution:
    def maxSumMinProduct(self,nums):
        from itertools import accumulate
        sums=[0]+list(accumulate(nums))
        stack=[-1]
        best=0
        for i,x in enumerate(nums+[0]):
            while stack[-1]>=0 and nums[stack[-1]]>=x:
                j=stack.pop()
                best=max(best,nums[j]*(sums[i]-sums[stack[-1]+1]))
            stack.append(i)
        return best%1000000007
