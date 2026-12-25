class Solution:
    def rob(self,nums):
        def line(xs):
            a=b=0
            for x in xs: a,b=b,max(b,a+x)
            return b
        return max(nums[0],line(nums[1:]),line(nums[:-1]))
