class Solution:
    def maximumScore(self, nums, k):
        i = j = k
        best = low = nums[k]
        while i or j<len(nums)-1:
            if j==len(nums)-1 or i and nums[i-1]>nums[j+1]:
                i -= 1
            else:
                j += 1
            low = min(low,nums[i],nums[j])
            best = max(best,low*(j-i+1))
        return best
