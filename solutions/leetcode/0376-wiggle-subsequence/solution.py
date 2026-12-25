class Solution:
    def wiggleMaxLength(self,nums):
        up=down=1
        for a,b in zip(nums,nums[1:]):
            if a<b: up=down+1
            if a>b: down=up+1
        return max(up,down)
