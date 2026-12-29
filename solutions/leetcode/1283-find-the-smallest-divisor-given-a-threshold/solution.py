class Solution:
    def smallestDivisor(self,nums,threshold):
        lo,hi=1,max(nums)
        while lo<hi:
            m=(lo+hi)//2
            if sum((x+m-1)//m for x in nums)>threshold: lo=m+1
            else: hi=m
        return lo
