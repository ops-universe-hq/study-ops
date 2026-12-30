class Solution:
    def longestAlternating(self,nums):
        up=down=u=d=ans=1
        prevU=prevD=1
        for i in range(1,len(nums)):
            x=nums[i]
            a=down+1 if x>nums[i-1] else 1
            b=up+1 if x<nums[i-1] else 1
            u,d=d+1 if x>nums[i-1] else 1,u+1 if x<nums[i-1] else 1
            if i>=2:
                if x>nums[i-2]: u=max(u,prevD+1)
                if x<nums[i-2]: d=max(d,prevU+1)
            prevU,prevD=up,down
            up,down=a,b
            ans=max(ans,u,d)
        return ans
