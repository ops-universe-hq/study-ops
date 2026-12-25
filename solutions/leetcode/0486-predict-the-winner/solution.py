class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        from functools import cache
        @cache
        def advantage(l,r):
            if l==r:return nums[l]
            return max(nums[l]-advantage(l+1,r),nums[r]-advantage(l,r-1))
        return advantage(0,len(nums)-1)>=0
