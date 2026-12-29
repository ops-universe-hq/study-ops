class Solution:
    def minimumSum(self, nums):
        suffix = nums[:]
        for i in range(len(nums)-2,-1,-1):
            suffix[i] = min(suffix[i],suffix[i+1])
        best = float('inf')
        left = nums[0]
        for i in range(1,len(nums)-1):
            if left<nums[i]>suffix[i+1]:
                best = min(best,left+nums[i]+suffix[i+1])
            left = min(left,nums[i])
        return best if best<float('inf') else -1
