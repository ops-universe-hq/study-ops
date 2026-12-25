class Solution:
    def countSpecialSubsequences(self, nums):
        a = b = c = 0
        m = 1000000007
        for x in nums:
            if x==0:
                a = (2*a+1)%m
            elif x==1:
                b = (2*b+a)%m
            else:
                c = (2*c+b)%m
        return c
