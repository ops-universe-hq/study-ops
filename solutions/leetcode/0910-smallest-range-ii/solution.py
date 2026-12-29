class Solution:
    def smallestRangeII(self,nums,k):
        nums.sort()
        ans=nums[-1]-nums[0]
        for a,b in zip(nums,nums[1:]):
            hi=max(a+k,nums[-1]-k)
            lo=min(b-k,nums[0]+k)
            ans=min(ans,hi-lo)
        return ans
