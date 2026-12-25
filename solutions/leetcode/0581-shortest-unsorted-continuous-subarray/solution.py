class Solution:
    def findUnsortedSubarray(self,nums):
        a=[i for i,x in enumerate(sorted(nums)) if nums[i]!=x]
        return a[-1]-a[0]+1 if a else 0
