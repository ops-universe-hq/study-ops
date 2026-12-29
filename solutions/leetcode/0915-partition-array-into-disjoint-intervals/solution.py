class Solution:
    def partitionDisjoint(self,nums):
        high=left=nums[0]
        split=1
        for i,x in enumerate(nums):
            high=max(high,x)
            if x<left:
                left=high
                split=i+1
        return split
