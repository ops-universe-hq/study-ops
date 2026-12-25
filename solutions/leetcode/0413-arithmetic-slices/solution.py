class Solution:
    def numberOfArithmeticSlices(self,nums):
        total=run=0
        for a,b,c in zip(nums,nums[1:],nums[2:]):
            run=run+1 if a+c==2*b else 0
            total+=run
        return total
