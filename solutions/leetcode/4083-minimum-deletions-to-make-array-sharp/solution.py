class Solution:
    def minDeletions(self, nums: list[int]) -> int:
        n = len(nums)
        # dp[x] = max length of a valid sharp subsequence ending with value x
        # Since nums[i] <= 100, values range from 1 to 100.
        dp = {}

        for x in nums:
            # We can start a new sequence with x (length 1)
            # Or append x to any previous sequence ending with y != x
            max_prev = 0
            for y, length in dp.items():
                if y != x:
                    if length > max_prev:
                        max_prev = length

            new_len = max_prev + 1
            if x not in dp or new_len > dp[x]:
                dp[x] = new_len

        max_sharp_len = max(dp.values()) if dp else 1
        return n - max_sharp_len
