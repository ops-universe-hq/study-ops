class Solution:
    def minIncrementForUnique(self,nums):
        prev=-1
        ans=0
        for x in sorted(nums):
            prev=max(x,prev+1)
            ans+=prev-x
        return ans
