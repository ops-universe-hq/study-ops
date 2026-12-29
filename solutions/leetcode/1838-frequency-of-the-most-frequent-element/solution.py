class Solution:
    def maxFrequency(self,nums,k):
        nums.sort()
        l=s=ans=0
        for i,x in enumerate(nums):
            s+=x
            while x*(i-l+1)-s>k:
                s-=nums[l]
                l+=1
            ans=max(ans,i-l+1)
        return ans
