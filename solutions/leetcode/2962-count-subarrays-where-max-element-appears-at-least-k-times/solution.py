class Solution:
    def countSubarrays(self, nums, k):
        peak = max(nums)
        count = left = ans = 0
        for x in nums:
            count += x==peak
            while count>=k:
                count -= nums[left]==peak
                left += 1
            ans += left
        return ans
