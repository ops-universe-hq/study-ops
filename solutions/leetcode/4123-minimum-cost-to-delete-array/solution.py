class Solution:
    def minCost(self,nums):
        even,odd=0,inf
        for x in nums[1:-1]:
            even,odd=min(even,odd+x),min(odd,even+x)
        return nums[0]+nums[-1]+even
