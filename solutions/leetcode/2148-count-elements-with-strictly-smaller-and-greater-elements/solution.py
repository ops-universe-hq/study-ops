class Solution:
    def countElements(self, nums: list[int]) -> int:
        if not nums:
            return 0
        min_val = min(nums)
        max_val = max(nums)
        count = 0
        for x in nums:
            if min_val < x < max_val:
                count += 1
        return count
