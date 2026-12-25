class Solution:
    def numSubarrayProductLessThanK(self,nums,k):
        if k<=1: return 0
        prod=1
        left=ans=0
        for i,x in enumerate(nums):
            prod*=x
            while prod>=k:
                prod//=nums[left]
                left+=1
            ans+=i-left+1
        return ans
