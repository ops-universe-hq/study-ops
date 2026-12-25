class Solution:
    def findMaximumScore(self, nums: list[int]) -> int:
        best=ans=0
        for x in nums[:-1]:best=max(best,x);ans+=best
        return ans
