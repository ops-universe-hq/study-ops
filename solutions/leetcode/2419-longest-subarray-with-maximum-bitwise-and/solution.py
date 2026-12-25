class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        max_val = max(nums)
        max_len = 0
        current_len = 0

        for x in nums:
            if x == max_val:
                current_len += 1
                if current_len > max_len:
                    max_len = current_len
            else:
                current_len = 0

        return max_len
