class Solution:
    def minOperationsToMakeMedianK(self, nums, k):
        nums.sort()
        m = len(nums)//2
        return sum(max(0,v-k) for v in nums[:m+1])+sum(max(0,k-v) for v in nums[m:])
