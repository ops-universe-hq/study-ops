class Solution:
    def maximumUniqueSubarray(self,nums):
        seen=set()
        l=ans=total=0
        for x in nums:
            while x in seen:
                total-=nums[l]
                seen.remove(nums[l])
                l+=1
            seen.add(x)
            total+=x
            ans=max(ans,total)
        return ans
