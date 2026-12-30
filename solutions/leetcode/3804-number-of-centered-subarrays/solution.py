class Solution:
    def centeredSubarrays(self, nums):
        ans = 0
        for i in range(len(nums)):
            seen = set()
            total = 0
            for x in nums[i:]:
                total += x
                seen.add(x)
                ans += total in seen
        return ans
