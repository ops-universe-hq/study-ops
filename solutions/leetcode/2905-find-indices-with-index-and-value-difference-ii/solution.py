class Solution:
    def findIndices(self, nums, indexDifference, valueDifference):
        lo = hi = 0
        for j in range(indexDifference,len(nums)):
            i = j-indexDifference
            if nums[i]<nums[lo]:
                lo = i
            if nums[i]>nums[hi]:
                hi = i
            for a in (lo,hi):
                if abs(nums[a]-nums[j])>=valueDifference:
                    return [a,j]
        return [-1,-1]
