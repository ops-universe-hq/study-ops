class Solution:
    def findDuplicates(self,nums):
        out=[]
        for x in nums:
            i=abs(x)-1
            if nums[i]<0: out.append(i+1)
            else: nums[i]*=-1
        return out
