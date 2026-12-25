class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        total_xor = 0
        for x in nums:
            total_xor ^= x

        if total_xor != 0:
            return len(nums)

        # If the total XOR is 0, we can drop any single element to make the XOR non-zero,
        # provided that not all elements are 0.
        # Wait, if all elements are 0, total XOR is 0, and removing any element leaves XOR as 0,
        # so no non-zero subsequence can be formed, return 0.
        # If there is at least one non-zero element, we can drop one element to make the total XOR non-zero,
        # and the length would be len(nums) - 1.

        if any(x != 0 for x in nums):
            return len(nums) - 1

        return 0
